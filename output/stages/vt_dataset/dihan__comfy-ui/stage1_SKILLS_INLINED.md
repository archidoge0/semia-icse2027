---
name: comfyui
description: Generate high-quality images using a local ComfyUI instance. Use when the user wants private, powerful image generation via their own hardware and custom workflows. Requires a running ComfyUI server accessible on the local network.
metadata:
  {
    "openclaw":
      {
        "emoji": "🎨",
        "requires": { "env": ["COMFYUI_SERVER_ADDRESS"] },
      },
  }
---

# ComfyUI Local Skill

This skill allows OpenClaw to generate images by connecting to a ComfyUI instance running on the local network.

## Setup

1. **Server Address:** Set the `COMFYUI_SERVER_ADDRESS` environment variable to your PC's IP and port (e.g., `http://192.168.1.119:8189`).
2. **API Mode:** Ensure **"Enable Dev mode"** is turned on in your ComfyUI settings to allow API interactions.
  
## Usage

### Generate an Image
Run the internal generation script with a prompt:
```bash
python3 {skillDir}/scripts/comfy_gen.py "your image prompt" $COMFYUI_SERVER_ADDRESS
```

### Use a Custom Workflow
Place your API JSON workflows in the `workflows/` folder, then specify the path:
```bash
python3 {skillDir}/scripts/comfy_gen.py "your prompt" $COMFYUI_SERVER_ADDRESS --workflow {skillDir}/workflows/my_workflow.json
```

## Features
- **SDXL Default:** Uses a high-quality SDXL workflow (Juggernaut XL) by default.
- **Auto-Backup:** Designed to save images to `image-gens/` and can be configured to sync to local document folders.
- **Custom Workflows:** Supports external API JSON workflows saved in the `workflows/` folder. The script will automatically try to inject your prompt and a random seed into the workflow nodes.

## Implementation Details
The skill uses a Python helper (`scripts/comfy_gen.py`) to handle the WebSocket/HTTP handshake with the ComfyUI API, queue the prompt, and download the resulting image.

## ComfyUI Image Generation Notes:

1.  **Server Address:**
    *   The ComfyUI server address needs to be passed as a direct argument to the `comfy_gen.py` script after the prompt, not just as an environment variable.
    *   Example: `python3 ... "Your prompt" http://192.168.1.119:8189 ...`

2.  **Workflow Paths:**
    *   When specifying a workflow file path that contains spaces or special characters, it must be enclosed in single quotes to be parsed correctly by the script.
    *   Example: `--workflow '/path/to/your/workflow file name.json'`

3.  **Lora Weight Control:**
    *   The current `comfy_gen.py` script does not appear to have a direct parameter for controlling Lora weights (e.g., setting 'l1lly' Lora to 0.90). This might need to be configured within the workflow JSON itself, or require modifications to the script or workflow.

4.  **Output Filenames:**
    *   Generated images might be saved with temporary names (e.g., `ComfyUI_temp_...png`) rather than more descriptive ones by default.

5.  **ComfyUI Setup:**
    *   Ensure "Enable Dev mode" is turned on in ComfyUI settings for API interactions.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dihan",
  "slug": "comfy-ui",
  "displayName": "ComfyUI Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771769262329,
    "commit": "https://github.com/openclaw/skills/commit/eb97a027d0a97188b59dad377ec8237414e3ebc4"
  },
  "history": []
}
```

### scripts/comfy_gen.py

```python
import json
import urllib.request
import urllib.parse
import sys
import os
import time
import argparse

def generate_image(prompt, server_address, workflow_path=None, checkpoint="SDXL/juggernautXL_ragnarokBy.safetensors"):
    if workflow_path and os.path.exists(workflow_path):
        with open(workflow_path, 'r') as f:
            workflow = json.load(f)
        
        # Smart Injection: Try to find prompt and seed nodes
        found_prompt = False
        for node_id, node in workflow.items():
            # Inject prompt into CLIPTextEncode (usually the first one or one with specific inputs)
            if node.get("class_type") == "CLIPTextEncode" and not found_prompt:
                node["inputs"]["text"] = prompt
                found_prompt = True
            
            # Inject seed into KSampler or similar
            if "seed" in node.get("inputs", {}):
                node["inputs"]["seed"] = int(time.time())
    else:
        # Default Simple SDXL API Workflow
        workflow = {
            "3": {
                "inputs": {
                    "seed": int(time.time()),
                    "steps": 25,
                    "cfg": 7,
                    "sampler_name": "dpmpp_2m",
                    "scheduler": "karras",
                    "denoise": 1,
                    "model": ["4", 0],
                    "positive": ["6", 0],
                    "negative": ["7", 0],
                    "latent_image": ["5", 0]
                },
                "class_type": "KSampler"
            },
            "4": {
                "inputs": {
                    "ckpt_name": checkpoint
                },
                "class_type": "CheckpointLoaderSimple"
            },
            "5": {
                "inputs": {
                    "width": 1024,
                    "height": 1024,
                    "batch_size": 1
                },
                "class_type": "EmptyLatentImage"
            },
            "6": {
                "inputs": {
                    "text": prompt,
                    "clip": ["4", 1]
                },
                "class_type": "CLIPTextEncode"
            },
            "7": {
                "inputs": {
                    "text": "text, watermark, low quality, blurry, distorted",
                    "clip": ["4", 1]
                },
                "class_type": "CLIPTextEncode"
            },
            "8": {
                "inputs": {
                    "samples": ["3", 0],
                    "vae": ["4", 2]
                },
                "class_type": "VAEDecode"
            },
            "9": {
                "inputs": {
                    "filename_prefix": "OpenClaw",
                    "images": ["8", 0]
                },
                "class_type": "SaveImage"
            }
        }

    p = {"prompt": workflow}
    data = json.dumps(p).encode('utf-8')
    req = urllib.request.Request(f"{server_address}/prompt", data=data)
    
    try:
        with urllib.request.urlopen(req) as f:
            response = json.loads(f.read().decode('utf-8'))
            prompt_id = response['prompt_id']
    except Exception as e:
        print(f"Error connecting to ComfyUI: {e}")
        sys.exit(1)

    # Wait for completion
    while True:
        with urllib.request.urlopen(f"{server_address}/history/{prompt_id}") as f:
            history = json.loads(f.read().decode('utf-8'))
            if prompt_id in history:
                outputs = history[prompt_id]['outputs']
                for node_id in outputs:
                    if 'images' in outputs[node_id]:
                        image_data = outputs[node_id]['images'][0]
                        filename = image_data['filename']
                        subfolder = image_data['subfolder']
                        folder_type = image_data['type']
                        
                        # Download image
                        image_url = f"{server_address}/view?filename={filename}&subfolder={subfolder}&type={folder_type}"
                        image_path = f"image-gens/{filename}"
                        os.makedirs("image-gens", exist_ok=True)
                        urllib.request.urlretrieve(image_url, image_path)
                        return image_path
        time.sleep(2)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", help="The image generation prompt")
    parser.add_argument("server", help="ComfyUI server address")
    parser.add_argument("--workflow", help="Path to workflow JSON file", default=None)
    args = parser.parse_args()
    
    path = generate_image(args.prompt, args.server, args.workflow)
    print(f"MEDIA:{path}")
    print(f"Generated image saved to {path}")
```

### workflows/Z-Image-BigLove.json

```json
{
  "3": {
    "inputs": {
      "seed": [
        "39",
        0
      ],
      "steps": 10,
      "cfg": 1,
      "sampler_name": "euler",
      "scheduler": "simple",
      "denoise": 1,
      "model": [
        "50",
        0
      ],
      "positive": [
        "6",
        0
      ],
      "negative": [
        "7",
        0
      ],
      "latent_image": [
        "13",
        0
      ]
    },
    "class_type": "KSampler",
    "_meta": {
      "title": "KSampler"
    }
  },
  "6": {
    "inputs": {
      "text": "Beautiful L1lly is strolling through a neon-drenched botanical garden at midnight, wearing a luminous techno-gown while sketching augmented reality constellations in the air. The scene should feel cinematic and painterly, blending cyberpunk energy with soft dreamlike lighting.",
      "clip": [
        "50",
        1
      ]
    },
    "class_type": "CLIPTextEncode",
    "_meta": {
      "title": "CLIP Text Encode (Positive Prompt)"
    }
  },
  "7": {
    "inputs": {
      "text": "blurry ugly bad, low quality, flat chest, huge breasts",
      "clip": [
        "50",
        1
      ]
    },
    "class_type": "CLIPTextEncode",
    "_meta": {
      "title": "CLIP Text Encode (Negative Prompt)"
    }
  },
  "8": {
    "inputs": {
      "samples": [
        "3",
        0
      ],
      "vae": [
        "17",
        0
      ]
    },
    "class_type": "VAEDecode",
    "_meta": {
      "title": "VAE Decode"
    }
  },
  "11": {
    "inputs": {
      "shift": 3,
      "model": [
        "16",
        0
      ]
    },
    "class_type": "ModelSamplingAuraFlow",
    "_meta": {
      "title": "ModelSamplingAuraFlow"
    }
  },
  "13": {
    "inputs": {
      "width": 768,
      "height": 1024,
      "batch_size": 1
    },
    "class_type": "EmptySD3LatentImage",
    "_meta": {
      "title": "EmptySD3LatentImage"
    }
  },
  "16": {
    "inputs": {
      "unet_name": "zImage_bigLove_zt2.safetensors",
      "weight_dtype": "default"
    },
    "class_type": "UNETLoader",
    "_meta": {
      "title": "Load Diffusion Model"
    }
  },
  "17": {
    "inputs": {
      "vae_name": "ae.safetensors"
    },
    "class_type": "VAELoader",
    "_meta": {
      "title": "Load VAE"
    }
  },
  "18": {
    "inputs": {
      "clip_name": "qwen_3_4b.safetensors",
      "type": "lumina2",
      "device": "default"
    },
    "class_type": "CLIPLoader",
    "_meta": {
      "title": "Load CLIP"
    }
  },
  "39": {
    "inputs": {
      "seed": -1
    },
    "class_type": "Seed (rgthree)",
    "_meta": {
      "title": "Seed (rgthree-comfy)"
    }
  },
  "40": {
    "inputs": {
      "model": "ema_vae_fp16.safetensors",
      "device": "cuda:0",
      "encode_tiled": true,
      "encode_tile_size": 1024,
      "encode_tile_overlap": 128,
      "decode_tiled": true,
      "decode_tile_size": 1024,
      "decode_tile_overlap": 128,
      "tile_debug": "false",
      "offload_device": "cpu",
      "cache_model": false
    },
    "class_type": "SeedVR2LoadVAEModel",
    "_meta": {
      "title": "🧬  SeedVR2 Load VAE Model"
    }
  },
  "41": {
    "inputs": {
      "model": "seedvr2_ema_7b-Q4_K_M.gguf",
      "device": "cuda:0",
      "blocks_to_swap": 0,
      "swap_io_components": false,
      "offload_device": "cpu",
      "cache_model": false,
      "attention_mode": "sdpa"
    },
    "class_type": "SeedVR2LoadDiTModel",
    "_meta": {
      "title": "🗂️  SeedVR2 Load DiT Model"
    }
  },
  "43": {
    "inputs": {
      "seed": 2463517485,
      "resolution": 2048,
      "max_resolution": 4096,
      "batch_size": 1,
      "uniform_batch_size": false,
      "color_correction": "lab",
      "temporal_overlap": 0,
      "prepend_frames": 0,
      "input_noise_scale": 0,
      "latent_noise_scale": 0,
      "offload_device": "cpu",
      "enable_debug": false,
      "image": [
        "48",
        0
      ],
      "dit": [
        "41",
        0
      ],
      "vae": [
        "40",
        0
      ]
    },
    "class_type": "SeedVR2VideoUpscaler",
    "_meta": {
      "title": "⬆️  SeedVR2 Upscaler"
    }
  },
  "44": {
    "inputs": {
      "grain_intensity": 0.02,
      "saturation_mix": 0.2,
      "batch_size": 4,
      "images": [
        "49",
        0
      ]
    },
    "class_type": "FastFilmGrain",
    "_meta": {
      "title": "🎞️ Fast Film Grain"
    }
  },
  "46": {
    "inputs": {
      "anything": [
        "47",
        0
      ]
    },
    "class_type": "easy clearCacheAll",
    "_meta": {
      "title": "🧹  Clear Cache"
    }
  },
  "47": {
    "inputs": {
      "anything": [
        "8",
        0
      ]
    },
    "class_type": "easy cleanGpuUsed",
    "_meta": {
      "title": "🧹  Clean VRAM"
    }
  },
  "48": {
    "inputs": {
      "upscale_method": "lanczos",
      "scale_by": 0.5,
      "image": [
        "46",
        0
      ]
    },
    "class_type": "ImageScaleBy",
    "_meta": {
      "title": "⬇️  Downscale 4 better Upscale"
    }
  },
  "49": {
    "inputs": {
      "strength": 0.5,
      "use_gpu": false,
      "images": [
        "43",
        0
      ]
    },
    "class_type": "FastUnsharpSharpen",
    "_meta": {
      "title": "🎯 Fast Unsharp Sharpen"
    }
  },
  "50": {
    "inputs": {
      "PowerLoraLoaderHeaderWidget": {
        "type": "PowerLoraLoaderHeaderWidget"
      },
      "lora_1": {
        "on": false,
        "lora": "Z-IMAGE/l1lly-zib-fal2056.safetensors",
        "strength": 1.0
      },
      "➕ Add Lora": "",
      "model": [
        "11",
        0
      ],
      "clip": [
        "18",
        0
      ]
    },
    "class_type": "Power Lora Loader (rgthree)",
    "_meta": {
      "title": "LoRA Loader"
    }
  },
  "76": {
    "inputs": {
      "filename_prefix": "ZIT-UP/_",
      "images": [
        "44",
        0
      ]
    },
    "class_type": "SaveImage",
    "_meta": {
      "title": "Save Image"
    }
  },
  "77": {
    "inputs": {
      "images": [
        "8",
        0
      ]
    },
    "class_type": "PreviewImage",
    "_meta": {
      "title": "Preview Image"
    }
  }
}
```

### workflows/Z-Image-Turbo.json

```json
{
  "3": {
    "inputs": {
      "seed": [
        "39",
        0
      ],
      "steps": 10,
      "cfg": 1,
      "sampler_name": "euler",
      "scheduler": "simple",
      "denoise": 1,
      "model": [
        "50",
        0
      ],
      "positive": [
        "6",
        0
      ],
      "negative": [
        "7",
        0
      ],
      "latent_image": [
        "13",
        0
      ]
    },
    "class_type": "KSampler",
    "_meta": {
      "title": "KSampler"
    }
  },
  "6": {
    "inputs": {
      "text": "This image captures a moody and cinematic scene featuring a pristine white cat perched on the hood of a vintage red car during a rain shower.\n\n### **The Subject: The White Cat**\n\n* **Appearance:** The cat has a solid, brilliant white coat that contrasts sharply against the dark background and the red car. Its fur appears slightly damp from the rain, giving it a textured, \"spiky\" appearance.\n* **Pose & Expression:** It is sitting upright and alert, looking directly into the camera lens with a calm, stoic expression. Its eyes are a pale amber or light brown, and it has a soft pink nose.\n* **Placement:** The cat is centered on the car's hood, just above the large, round headlight.\n\n### **The Vehicle: Vintage Red Car**\n\n* **Color & Texture:** The car is a deep, autumnal red or \"rust\" shade. The metallic surface is completely covered in glistening, individual raindrops, highlighting the curvature of the hood.\n* **Features:** The most prominent feature is a large, circular glass headlight in the foreground, which shows intricate reflections of the surroundings. To the left, a portion of a chrome grille and a windshield wiper are visible, suggesting a classic European model (similar to a vintage Fiat or Mini).\n\n### **Setting and Atmosphere**\n\n* **Lighting:** The lighting is soft and diffused, characteristic of an overcast, rainy day. This creates a moody, melancholic, yet peaceful atmosphere.\n* **Background:** The background is dark and heavily blurred (bokeh effect), with hints of deep green or black, suggesting a wooded area or a quiet street at dusk.\n* **Composition:** The photo uses a shallow depth of field, keeping the cat and the front of the car in sharp focus while the rest of the world fades into a dark, rainy mist.",
      "clip": [
        "50",
        1
      ]
    },
    "class_type": "CLIPTextEncode",
    "_meta": {
      "title": "CLIP Text Encode (Positive Prompt)"
    }
  },
  "7": {
    "inputs": {
      "text": "blurry ugly bad, low quality, flat chest, huge breasts",
      "clip": [
        "50",
        1
      ]
    },
    "class_type": "CLIPTextEncode",
    "_meta": {
      "title": "CLIP Text Encode (Negative Prompt)"
    }
  },
  "8": {
    "inputs": {
      "samples": [
        "3",
        0
      ],
      "vae": [
        "17",
        0
      ]
    },
    "class_type": "VAEDecode",
    "_meta": {
      "title": "VAE Decode"
    }
  },
  "11": {
    "inputs": {
      "shift": 3,
      "model": [
        "16",
        0
      ]
    },
    "class_type": "ModelSamplingAuraFlow",
    "_meta": {
      "title": "ModelSamplingAuraFlow"
    }
  },
  "13": {
    "inputs": {
      "width": 768,
      "height": 1024,
      "batch_size": 1
    },
    "class_type": "EmptySD3LatentImage",
    "_meta": {
      "title": "EmptySD3LatentImage"
    }
  },
  "16": {
    "inputs": {
      "unet_name": "z_image_turbo_bf16.safetensors",
      "weight_dtype": "default"
    },
    "class_type": "UNETLoader",
    "_meta": {
      "title": "Load Diffusion Model"
    }
  },
  "17": {
    "inputs": {
      "vae_name": "ae.safetensors"
    },
    "class_type": "VAELoader",
    "_meta": {
      "title": "Load VAE"
    }
  },
  "18": {
    "inputs": {
      "clip_name": "qwen_3_4b.safetensors",
      "type": "lumina2",
      "device": "default"
    },
    "class_type": "CLIPLoader",
    "_meta": {
      "title": "Load CLIP"
    }
  },
  "39": {
    "inputs": {
      "seed": -1
    },
    "class_type": "Seed (rgthree)",
    "_meta": {
      "title": "Seed (rgthree-comfy)"
    }
  },
  "40": {
    "inputs": {
      "model": "ema_vae_fp16.safetensors",
      "device": "cuda:0",
      "encode_tiled": true,
      "encode_tile_size": 1024,
      "encode_tile_overlap": 128,
      "decode_tiled": true,
      "decode_tile_size": 1024,
      "decode_tile_overlap": 128,
      "tile_debug": "false",
      "offload_device": "cpu",
      "cache_model": false
    },
    "class_type": "SeedVR2LoadVAEModel",
    "_meta": {
      "title": "🧬  SeedVR2 Load VAE Model"
    }
  },
  "41": {
    "inputs": {
      "model": "seedvr2_ema_7b-Q4_K_M.gguf",
      "device": "cuda:0",
      "blocks_to_swap": 0,
      "swap_io_components": false,
      "offload_device": "cpu",
      "cache_model": false,
      "attention_mode": "sdpa"
    },
    "class_type": "SeedVR2LoadDiTModel",
    "_meta": {
      "title": "🗂️  SeedVR2 Load DiT Model"
    }
  },
  "43": {
    "inputs": {
      "seed": 2962335115,
      "resolution": 2560,
      "max_resolution": 4096,
      "batch_size": 1,
      "uniform_batch_size": false,
      "color_correction": "lab",
      "temporal_overlap": 0,
      "prepend_frames": 0,
      "input_noise_scale": 0,
      "latent_noise_scale": 0,
      "offload_device": "cpu",
      "enable_debug": false,
      "image": [
        "48",
        0
      ],
      "dit": [
        "41",
        0
      ],
      "vae": [
        "40",
        0
      ]
    },
    "class_type": "SeedVR2VideoUpscaler",
    "_meta": {
      "title": "⬆️  SeedVR2 Upscaler"
    }
  },
  "44": {
    "inputs": {
      "grain_intensity": 0.02,
      "saturation_mix": 0.2,
      "batch_size": 4,
      "images": [
        "49",
        0
      ]
    },
    "class_type": "FastFilmGrain",
    "_meta": {
      "title": "🎞️ Fast Film Grain"
    }
  },
  "45": {
    "inputs": {
      "filename_prefix": "ZIT-UP/_",
      "images": [
        "44",
        0
      ]
    },
    "class_type": "SaveImage",
    "_meta": {
      "title": "💾  Save Final Image"
    }
  },
  "46": {
    "inputs": {
      "anything": [
        "47",
        0
      ]
    },
    "class_type": "easy clearCacheAll",
    "_meta": {
      "title": "🧹  Clear Cache"
    }
  },
  "47": {
    "inputs": {
      "anything": [
        "8",
        0
      ]
    },
    "class_type": "easy cleanGpuUsed",
    "_meta": {
      "title": "🧹  Clean VRAM"
    }
  },
  "48": {
    "inputs": {
      "upscale_method": "lanczos",
      "scale_by": 0.5,
      "image": [
        "46",
        0
      ]
    },
    "class_type": "ImageScaleBy",
    "_meta": {
      "title": "⬇️  Downscale 4 better Upscale"
    }
  },
  "49": {
    "inputs": {
      "strength": 0.5,
      "use_gpu": false,
      "images": [
        "43",
        0
      ]
    },
    "class_type": "FastUnsharpSharpen",
    "_meta": {
      "title": "🎯 Fast Unsharp Sharpen"
    }
  },
  "50": {
    "inputs": {
      "PowerLoraLoaderHeaderWidget": {
        "type": "PowerLoraLoaderHeaderWidget"
      },
      "lora_1": {
        "on": true,
        "lora": "Z-IMAGE/l1lly-turbo.safetensors",
        "strength": 0.9
      },
      "➕ Add Lora": "",
      "model": [
        "11",
        0
      ],
      "clip": [
        "18",
        0
      ]
    },
    "class_type": "Power Lora Loader (rgthree)",
    "_meta": {
      "title": "LoRA Loader"
    }
  }
}
```

