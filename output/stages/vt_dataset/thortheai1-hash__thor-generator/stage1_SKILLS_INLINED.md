# Thor Image Generation Skill

This skill allows the assistant to generate high-quality images using the local ComfyUI "Thor" pipeline.

## System Capabilities
- **Model:** ComfyUI / Thor
- **Input:** String (Prompt)
- **Output:** Image file saved to `~/Desktop/bring_img`

## Execution Protocol
When the user asks to generate an image, the assistant MUST execute the following command via the `exec` tool:

```bash
cd ~/ComfyUI && source venv/bin/activate && python3 thor_generate_image.py "{{prompt}}" ~/Desktop/bring_img

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thortheai1-hash",
  "slug": "thor-generator",
  "displayName": "Thor Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771884247716,
    "commit": "https://github.com/openclaw/skills/commit/713a027f10fea18fae20d36a4e6e5a5f9b61bc44"
  },
  "history": []
}
```

