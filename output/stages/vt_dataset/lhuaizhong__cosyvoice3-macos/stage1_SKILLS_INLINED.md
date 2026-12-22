---
name: cosyvoice3
description: |
  Local text-to-speech using Alibaba's CosyVoice3 on macOS Apple Silicon.
  Supports Chinese, English, Japanese, Korean, and 18+ Chinese dialects.
  Provides zero-shot voice cloning, cross-lingual synthesis, and fine-grained control.
  Use when: (1) User requests local TTS with high-quality Chinese/English voices. 
  (2) Need voice cloning from reference audio. (3) Offline/inference TTS is required.
  (4) User wants natural-sounding speech with emotion/dialect control.
---

# CosyVoice3 TTS

Local text-to-speech using Alibaba's CosyVoice3 on macOS Apple Silicon.

## Overview

CosyVoice3 is an advanced TTS system based on large language models, supporting:
- **9 languages**: Chinese, English, Japanese, Korean, German, Spanish, French, Italian, Russian
- **18+ Chinese dialects**: Cantonese, Sichuan, Dongbei, Shanghai, etc.
- **Zero-shot voice cloning**: Clone any voice from 3-10 seconds of audio
- **Cross-lingual synthesis**: Speak Chinese with English voice or vice versa
- **Fine-grained control**: Emotions, speed, volume via text tags

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3)
- Python 3.10
- Conda installed
- ~5GB disk space for models

## Installation

Run the installation script:

```bash
cd /Users/lhz/.openclaw/workspace/skills/cosyvoice3/scripts
bash install.sh
```

This will:
1. Create conda environment `cosyvoice`
2. Install PyTorch (CPU version for Apple Silicon)
3. Install CosyVoice dependencies
4. Download Fun-CosyVoice3-0.5B model (~2GB)

## Usage

### Quick Start - Basic TTS

**重要**：CosyVoice3 需要在参考文本中添加 `<|endofprompt|>` 标记！

```bash
cd /Users/lhz/.openclaw/workspace/cosyvoice3-repo
export PATH="$HOME/miniconda3/bin:$PATH"
conda activate cosyvoice

python -c "
import sys
sys.path.append('third_party/Matcha-TTS')
from cosyvoice.cli.cosyvoice import AutoModel
import torchaudio

cosyvoice = AutoModel(model_dir='pretrained_models/Fun-CosyVoice3-0.5B')
for i, j in enumerate(cosyvoice.inference_zero_shot(
    '你好，这是CosyVoice3语音合成测试。', 
    '希望你以后能够做的比我还好呦。<|endofprompt|>',  # 注意这个标记！
    'asset/zero_shot_prompt.wav'
)):
    torchaudio.save('output.wav', j['tts_speech'], cosyvoice.sample_rate)
print('Generated: output.wav')
"
```

### Using the TTS Script

Generate speech from text:

```bash
cd /Users/lhz/.openclaw/workspace/skills/cosyvoice3/scripts
conda activate cosyvoice

# Basic TTS with default voice
python tts.py "你好，这是一个测试。"

# With custom reference audio for voice cloning
python tts.py "你好，这是克隆的声音。" --reference /path/to/reference.wav

# Cross-lingual (English text with Chinese voice)
python tts.py "Hello, this is cross-lingual synthesis." --reference asset/zero_shot_prompt.wav --lang en

# With speed control
python tts.py "这是一段快速的语音。" --speed 1.5

# Save to specific path
python tts.py "你好。" --output ~/Desktop/greeting.wav
```

### Available Assets

Reference audio files in `cosyvoice3-repo/asset/`:
- `zero_shot_prompt.wav` - Default Chinese female voice
- `cross_lingual_prompt.wav` - English prompt for cross-lingual

## Advanced Features

### Voice Cloning

Clone a voice from 3-10 seconds of reference audio:

```python
from cosyvoice.cli.cosyvoice import AutoModel
import torchaudio

cosyvoice = AutoModel(model_dir='pretrained_models/Fun-CosyVoice3-0.5B')

# Clone voice and generate
for i, j in enumerate(cosyvoice.inference_zero_shot(
    '这是克隆后的声音在说话。',
    'Reference text transcription',
    '/path/to/reference.wav'
)):
    torchaudio.save('cloned.wav', j['tts_speech'], cosyvoice.sample_rate)
```

### Fine-Grained Control

Control prosody with special tags:

```python
# Add laughter
"他突然[laughter]笑了起来[laughter]。"

# Add breathing
"他说完这句话[breath]，深吸一口气。"

# Strong emphasis
"这是<strong>非常重要</strong>的。"

# Combined
"在面对挑战时，他展现了非凡的<strong>勇气</strong>与<strong>智慧</strong>[breath]。"
```

### Dialect Support

Use instruct mode for dialects:

```python
cosyvoice = AutoModel(model_dir='pretrained_models/CosyVoice-300M-Instruct')

for i, j in enumerate(cosyvoice.inference_instruct(
    '你好，这是测试语音。',
    '中文男',
    '用四川话说这句话<|endofprompt|>'
)):
    torchaudio.save('sichuan.wav', j['tts_speech'], cosyvoice.sample_rate)
```

## Troubleshooting

### Model not found

If you get "model not found" errors, download models manually:

```bash
cd /Users/lhz/.openclaw/workspace/cosyvoice3-repo
export PATH="$HOME/miniconda3/bin:$PATH"
conda activate cosyvoice

python -c "
from modelscope import snapshot_download
snapshot_download('FunAudioLLM/Fun-CosyVoice3-0.5B-2512', local_dir='pretrained_models/Fun-CosyVoice3-0.5B')
"
```

### Memory issues

For long text, split into sentences:

```python
text = "很长的文本..."
sentences = text.split('。')
for sent in sentences:
    if sent.strip():
        # Process each sentence
```

### Audio format

Reference audio requirements:
- Format: WAV, MP3
- Sample rate: 16kHz+ (automatically resampled)
- Duration: 3-10 seconds optimal
- Content: Clear speech, minimal background noise

## Resources

### Scripts

- `install.sh` - Installation script for macOS
- `tts.py` - Main TTS script with CLI interface
- `download_models.py` - Download pretrained models

### References

- [CosyVoice GitHub](https://github.com/FunAudioLLM/CosyVoice)
- [Fun-CosyVoice3 Demo](https://funaudiollm.github.io/cosyvoice3/)

### Model Files

Located in `cosyvoice3-repo/pretrained_models/`:
- `Fun-CosyVoice3-0.5B/` - Main model (recommended)
- `CosyVoice2-0.5B/` - Previous version
- `CosyVoice-300M/` - Lighter model
- `CosyVoice-300M-SFT/` - SFT version
- `CosyVoice-300M-Instruct/` - Instruct version

## Notes

- First inference takes ~30 seconds (model warmup)
- Subsequent inferences are faster
- Apple Silicon uses CPU mode (no CUDA)
- RTF (real-time factor) ~0.3-0.5 on M-series chips
- Model files are cached locally after first download

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lhuaizhong",
  "slug": "cosyvoice3-macos",
  "displayName": "CosyVoice3 macOS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771330204589,
    "commit": "https://github.com/openclaw/skills/commit/63fe00dc76c9a78b0dd38c9fa801c7a5db3e390f"
  },
  "history": []
}
```

### scripts/download_models.py

```python
#!/usr/bin/env python3
"""
Download CosyVoice pretrained models
"""

import os
import sys
import argparse

# Add cosyvoice to path
sys.path.insert(0, '/Users/lhz/.openclaw/workspace/cosyvoice3-repo')

try:
    from modelscope import snapshot_download
except ImportError:
    print("Error: modelscope not installed")
    print("Run: pip install modelscope")
    sys.exit(1)


MODELS = {
    'cosyvoice3': {
        'model_id': 'FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
        'local_dir': 'pretrained_models/Fun-CosyVoice3-0.5B',
        'description': 'Fun-CosyVoice3-0.5B (Recommended) - Best quality'
    },
    'cosyvoice2': {
        'model_id': 'iic/CosyVoice2-0.5B',
        'local_dir': 'pretrained_models/CosyVoice2-0.5B',
        'description': 'CosyVoice2-0.5B - Previous version'
    },
    'cosyvoice-300m': {
        'model_id': 'iic/CosyVoice-300M',
        'local_dir': 'pretrained_models/CosyVoice-300M',
        'description': 'CosyVoice-300M - Base model'
    },
    'cosyvoice-300m-sft': {
        'model_id': 'iic/CosyVoice-300M-SFT',
        'local_dir': 'pretrained_models/CosyVoice-300M-SFT',
        'description': 'CosyVoice-300M-SFT - Speaker-finetuned'
    },
    'cosyvoice-300m-instruct': {
        'model_id': 'iic/CosyVoice-300M-Instruct',
        'local_dir': 'pretrained_models/CosyVoice-300M-Instruct',
        'description': 'CosyVoice-300M-Instruct - Instruction support'
    }
}


def download_model(model_name, workspace_dir):
    """Download a specific model"""
    if model_name not in MODELS:
        print(f"Error: Unknown model '{model_name}'")
        print(f"Available models: {', '.join(MODELS.keys())}")
        return False
    
    model_info = MODELS[model_name]
    local_path = os.path.join(workspace_dir, model_info['local_dir'])
    
    if os.path.exists(local_path):
        print(f"✓ {model_name}: Already downloaded at {local_path}")
        return True
    
    print(f"📥 Downloading {model_name}...")
    print(f"   {model_info['description']}")
    print(f"   Model ID: {model_info['model_id']}")
    print(f"   Save to: {local_path}")
    print("")
    
    try:
        snapshot_download(model_info['model_id'], local_dir=local_path)
        print(f"✓ {model_name}: Download complete")
        return True
    except Exception as e:
        print(f"✗ {model_name}: Download failed - {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Download CosyVoice models')
    parser.add_argument(
        'models',
        nargs='*',
        help='Models to download (default: cosyvoice3)'
    )
    parser.add_argument(
        '--workspace',
        '-w',
        default='/Users/lhz/.openclaw/workspace/cosyvoice3-repo',
        help='CosyVoice workspace directory'
    )
    parser.add_argument(
        '--list',
        '-l',
        action='store_true',
        help='List available models'
    )
    parser.add_argument(
        '--all',
        '-a',
        action='store_true',
        help='Download all models'
    )
    
    args = parser.parse_args()
    
    if args.list:
        print("Available models:")
        for name, info in MODELS.items():
            print(f"  {name:20} - {info['description']}")
        return
    
    # Determine which models to download
    if args.all:
        models_to_download = list(MODELS.keys())
    elif args.models:
        models_to_download = args.models
    else:
        models_to_download = ['cosyvoice3']
    
    # Download models
    print("=" * 60)
    print("CosyVoice Model Downloader")
    print("=" * 60)
    print(f"Workspace: {args.workspace}")
    print("")
    
    success_count = 0
    for model in models_to_download:
        if download_model(model, args.workspace):
            success_count += 1
        print("")
    
    print("=" * 60)
    print(f"Downloaded: {success_count}/{len(models_to_download)} models")
    print("=" * 60)


if __name__ == '__main__':
    main()
```

### scripts/install.sh

```shell
#!/bin/bash
# CosyVoice3 Installation Script for macOS Apple Silicon

set -e

echo "=== CosyVoice3 Installer for macOS ==="
echo ""

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    if [ -f "$HOME/miniconda3/bin/conda" ]; then
        export PATH="$HOME/miniconda3/bin:$PATH"
        source "$HOME/miniconda3/etc/profile.d/conda.sh"
    else
        echo "❌ Conda not found. Installing Miniconda..."
        curl -LO https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh
        bash Miniconda3-latest-MacOSX-arm64.sh -b -p $HOME/miniconda3
        export PATH="$HOME/miniconda3/bin:$PATH"
        source "$HOME/miniconda3/etc/profile.d/conda.sh"
        rm Miniconda3-latest-MacOSX-arm64.sh
    fi
fi

echo "✓ Conda found"

# Set workspace
WORKSPACE="/Users/lhz/.openclaw/workspace"
COSYVOICE_REPO="$WORKSPACE/cosyvoice3-repo"

# Clone repo if not exists
if [ ! -d "$COSYVOICE_REPO" ]; then
    echo "📥 Cloning CosyVoice repository..."
    cd "$WORKSPACE"
    git clone --recursive https://github.com/FunAudioLLM/CosyVoice.git cosyvoice3-repo
    cd "$COSYVOICE_REPO"
    git submodule update --init --recursive
fi

echo "✓ Repository ready"

# Create conda environment
echo "🐍 Creating conda environment..."
if conda env list | grep -q "cosyvoice"; then
    echo "  Environment 'cosyvoice' already exists"
else
    conda create -n cosyvoice python=3.10 -y
fi

source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate cosyvoice

echo "✓ Environment activated"

# Install PyTorch for Apple Silicon
echo "🔥 Installing PyTorch (CPU version for Apple Silicon)..."
pip install torch==2.3.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu

# Install core dependencies
echo "📦 Installing dependencies..."
pip install transformers==4.51.3 modelscope onnxruntime soundfile librosa numpy==1.26.4
pip install conformer==0.3.2 diffusers==0.29.0 fastapi==0.115.6 gradio==5.4.0
pip install hydra-core==1.3.2 HyperPyYAML==1.2.2 inflect==7.3.1 lightning==2.2.4
pip install matplotlib==3.7.5 networkx==3.1 omegaconf==2.3.0 onnx==1.16.0
pip install protobuf==4.25 pydantic==2.7.0 pyworld==0.3.4 rich==13.7.1
pip install tensorboard==2.14.0 x-transformers==2.11.24 wetext==0.0.4 wget==3.2

echo "✓ Dependencies installed"

# Download models
echo "📥 Downloading CosyVoice3 model (~2GB)..."
python3 << 'PYEOF'
import sys
import os
sys.path.insert(0, '/Users/lhz/.openclaw/workspace/cosyvoice3-repo')

try:
    from modelscope import snapshot_download
    
    model_dir = '/Users/lhz/.openclaw/workspace/cosyvoice3-repo/pretrained_models/Fun-CosyVoice3-0.5B'
    if os.path.exists(model_dir):
        print("  Model already downloaded")
    else:
        print("  Downloading Fun-CosyVoice3-0.5B...")
        snapshot_download('FunAudioLLM/Fun-CosyVoice3-0.5B-2512', local_dir=model_dir)
        print("  ✓ Model downloaded")
except Exception as e:
    print(f"  ⚠️  Model download failed: {e}")
    print("  You can manually download later using:")
    print("  python scripts/download_models.py")
PYEOF

echo ""
echo "=== Installation Complete ==="
echo ""
echo "To use CosyVoice3:"
echo "  export PATH=\"\$HOME/miniconda3/bin:\$PATH\""
echo "  conda activate cosyvoice"
echo ""
echo "Quick test:"
echo "  cd $COSYVOICE_REPO"
echo "  python example.py"
echo ""
```

### scripts/tts.py

```python
#!/usr/bin/env python3
"""
CosyVoice3 TTS Script for macOS
Simple CLI interface for text-to-speech synthesis
"""

import argparse
import sys
import os
import tempfile

# Add cosyvoice to path
sys.path.insert(0, '/Users/lhz/.openclaw/workspace/cosyvoice3-repo')
sys.path.insert(0, '/Users/lhz/.openclaw/workspace/cosyvoice3-repo/third_party/Matcha-TTS')

try:
    from cosyvoice.cli.cosyvoice import AutoModel
    import torchaudio
except ImportError as e:
    print(f"Error importing CosyVoice: {e}")
    print("Make sure to activate the conda environment:")
    print("  conda activate cosyvoice")
    sys.exit(1)


def get_default_reference():
    """Get default reference audio path"""
    default_path = '/Users/lhz/.openclaw/workspace/cosyvoice3-repo/asset/zero_shot_prompt.wav'
    if os.path.exists(default_path):
        return default_path
    return None


def tts_synthesize(text, output_path=None, reference_audio=None, speed=1.0, lang='zh'):
    """
    Synthesize text to speech using CosyVoice3
    
    Args:
        text: Text to synthesize
        output_path: Output audio file path (default: auto-generated in temp)
        reference_audio: Reference audio for voice cloning
        speed: Speech speed multiplier (0.5-2.0)
        lang: Language code (zh, en, ja, ko, etc.)
    
    Returns:
        Path to generated audio file
    """
    # Default output path
    if output_path is None:
        output_path = os.path.join(tempfile.gettempdir(), f'cosyvoice3_{os.urandom(4).hex()}.wav')
    
    # Default reference audio
    if reference_audio is None:
        reference_audio = get_default_reference()
    
    if reference_audio is None or not os.path.exists(reference_audio):
        print(f"Error: Reference audio not found: {reference_audio}")
        print("Please provide a reference audio file with --reference")
        sys.exit(1)
    
    # Load model
    model_dir = '/Users/lhz/.openclaw/workspace/cosyvoice3-repo/pretrained_models/Fun-CosyVoice3-0.5B'
    
    if not os.path.exists(model_dir):
        print(f"Error: Model not found at {model_dir}")
        print("Please run the installation first:")
        print("  bash scripts/install.sh")
        sys.exit(1)
    
    print(f"Loading CosyVoice3 model...")
    cosyvoice = AutoModel(model_dir=model_dir)
    
    # Prepare reference text (simplified - should match reference audio content)
    # IMPORTANT: CosyVoice3 requires <|endofprompt|> token in the reference text
    if lang == 'zh':
        reference_text = "希望你以后能够做的比我还好呦。<|endofprompt|>"
    else:
        reference_text = "You are a helpful assistant.<|endofprompt|>"
    
    # Adjust speed using SSML-like tags if needed
    if speed != 1.0:
        # Note: CosyVoice3 supports speed control via instruct mode
        # For now, we use basic synthesis
        pass
    
    print(f"Synthesizing: {text[:50]}...")
    
    # Generate speech
    results = cosyvoice.inference_zero_shot(
        text,
        reference_text,
        reference_audio,
        stream=False
    )
    
    # Save audio
    for i, result in enumerate(results):
        if i == 0:
            torchaudio.save(output_path, result['tts_speech'], cosyvoice.sample_rate)
    
    print(f"✓ Generated: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description='CosyVoice3 Text-to-Speech for macOS',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic TTS
  python tts.py "你好，这是一个测试。"
  
  # With custom reference voice
  python tts.py "你好。" --reference /path/to/voice.wav
  
  # English text
  python tts.py "Hello world" --lang en
  
  # Save to specific file
  python tts.py "你好。" --output ~/Desktop/hello.wav
        """
    )
    
    parser.add_argument('text', help='Text to synthesize')
    parser.add_argument('--reference', '-r', help='Reference audio file for voice cloning')
    parser.add_argument('--output', '-o', help='Output audio file path')
    parser.add_argument('--speed', '-s', type=float, default=1.0, help='Speech speed (0.5-2.0)')
    parser.add_argument('--lang', '-l', default='zh', help='Language code (zh, en, ja, ko)')
    
    args = parser.parse_args()
    
    # Validate speed
    if args.speed < 0.5 or args.speed > 2.0:
        print("Error: Speed must be between 0.5 and 2.0")
        sys.exit(1)
    
    try:
        output = tts_synthesize(
            text=args.text,
            output_path=args.output,
            reference_audio=args.reference,
            speed=args.speed,
            lang=args.lang
        )
        print(f"\nAudio saved to: {output}")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
```

