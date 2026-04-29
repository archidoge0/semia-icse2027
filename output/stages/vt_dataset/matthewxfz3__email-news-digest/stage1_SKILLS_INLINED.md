---
name: email-news-digest
description: Summarize recent emails, generate a thematic image, and send a formatted HTML email report with the summary and image. Use for daily news digests, project updates, or any email-based reporting that needs visual enhancement and rich formatting.
---

# Email News Digest

This skill automates the process of creating an AI-powered news digest from your recent emails, generating a relevant image, and sending a formatted HTML report.

## Usage

To use this skill, run the `process_and_send.sh` script with the required parameters:

```bash
skills/email-news-digest/scripts/process_and_send.sh \
    --recipients "matthewxfz@gmail.com,salonigoel.ssc@gmail.com" \
    --email-query "newer_than:2d subject:news" \
    --image-prompt "A sharp, modern western style image representing AI growth, fierce competition, and diverse applications."
```

### Parameters

*   `--recipients`: Comma-separated list of email addresses to send the digest to.
*   `--email-query`: Gmail search query to filter recent emails (e.g., "newer_than:2d subject:AI"). See [email-filters.md](references/email-filters.md) for more examples.
*   `--image-prompt`: A descriptive prompt for the AI image generation.

## How it Works

1.  **Email Retrieval:** Fetches the most recent email matching your query.
2.  **Content Summarization:** Extracts content and generates a structured summary (TL;DR, main title, and sections) using an internal Python script. (Note: The summarization script currently uses a placeholder summary; future enhancements will integrate a full LLM for dynamic summarization.)
3.  **Image Generation:** Creates a thematic image using the `nano-banana-pro` skill based on your `image-prompt`.
4.  **HTML Report Assembly:** Constructs a dynamic HTML email body using a template, incorporating the summary and a reference to the generated image.
5.  **Email Dispatch:** Sends the formatted HTML email with the image as an attachment using `gog gmail send`, employing a robust Base64 encoding/decoding method to handle complex HTML content safely.

## Summarization Standards

To ensure high-quality output, the summarization process within this skill adheres to the following standards:

*   **Key Insights & Trends:** Prioritize extracting major announcements, significant developments, and overarching trends rather than mere factual recitations.
*   **Conciseness:** The TL;DR should be 3-4 sentences, providing a quick overview. Detailed sections should elaborate succinctly.
*   **Accuracy & Fidelity:** Summaries must faithfully represent the original content without introducing new information or distorting facts.
*   **Clarity & Professionalism:** Use clear, straightforward, and professional language. Avoid jargon where simpler terms suffice.
*   **Bias Neutrality:** Summaries should be objective, presenting information as-is without injecting personal opinions or biases.

## Implementation Standards (Summarization Component)

*   **Modularity:** The summarization logic resides in `scripts/summarize_content.py` to ensure it's self-contained and easily upgradable.
*   **Input/Output:** The script should accept raw email content (or extracted text) as input and output a structured JSON object containing the TL;DR, main title, and markdown-formatted sections.
*   **Future LLM Integration:** The current Python script uses a placeholder. Future development will focus on integrating a robust Large Language Model (LLM) API (e.g., Gemini) to perform dynamic, context-aware summarization based on these standards.

## References

*   [email-filters.md](references/email-filters.md): Provides examples of Gmail search operators.
*   [html-template.html](references/html-template.html): The HTML structure used for the email report.

## [Additional Markdown]

### references/email-filters.md

# Email Filters Reference

Use these Gmail search operators to refine your email query:

*   `from:sender@example.com`
*   `to:recipient@example.com`
*   `subject:keyword`
*   `has:attachment`
*   `newer_than:Xd` (X days)
*   `older_than:Xm` (X months)
*   `is:unread`
*   `category:promotions`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "matthewxfz3",
  "slug": "email-news-digest",
  "displayName": "Email News Digest",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770370521536,
    "commit": "https://github.com/openclaw/skills/commit/a8cca836cbb361fef173e970066262193f3e3d96"
  },
  "history": []
}
```

### references/html-template.html

```html
<!DOCTYPE html>
<html>
<head>
<style>
body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
.container { max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
h1, h2, h3 { color: #0056b3; }
strong { font-weight: bold; }
img { max-width: 100%; height: auto; display: block; margin: 0 auto 20px auto; }
</style>
</head>
<body>
<div class="container">
    <img src="cid:{{image_cid}}" alt="AI News Digest Image" style="max-width: 100%; height: auto; display: block; margin-bottom: 20px;">
    <h1>{{tldr_summary}}</h1>
    <hr>
    <h2>{{main_title}}</h2>
    {{sections_html}}
</div>
</body>
</html>
```

### scripts/process_and_send.sh

```shell
#!/bin/bash\n\n# Exit on error\nset -e\n\n# --- Parameters ---\nRECIPIENTS=\"\"\nEMAIL_QUERY=\"\"\nIMAGE_PROMPT=\"\"\n\n# Parse arguments\nwhile (( \"$#\" )); do\n  case \"$1\" in\n    --recipients)\n      RECIPIENTS=\"$2\"\n      shift 2\n      ;;\n    --email-query)\n      EMAIL_QUERY=\"$2\"\n      shift 2\n      ;;\n    --image-prompt)\n      IMAGE_PROMPT=\"$2\"\n      shift 2\n      ;;\n    --)\n      shift\n      break\n      ;;\n    -*|--*=)\n      echo \"Error: Unsupported flag $1\" >&2\n      exit 1\n      ;;\n    *)\n      break\n      ;;\n  esac\ndone\n\n# Validate parameters\nif [ -z \"$RECIPIENTS\" ] || [ -z \"$EMAIL_QUERY\" ] || [ -z \"$IMAGE_PROMPT\" ]; then\n  echo \"Usage: $0 --recipients \\\"email1,email2\\\" --email-query \\\"newer_than:2d\\\" --image-prompt \\\"AI news image\\\"\" >&2\n  exit 1\nfi\n\n# --- Configuration ---\nSKILL_DIR=\"$(dirname \"$0\")\"\nNANO_BANANA_PRO_SCRIPT=\"/home/matthew/.openclaw/lib/node_modules/openclaw/skills/nano-banana-pro/scripts/generate_image.py\"\nSUMMARIZE_SCRIPT=\"${SKILL_DIR}/summarize_content.py\"\nEMAIL_DIGEST_DIR=\"memory/$(date +%Y-%m-%d)-email-digests\"\nIMAGE_FILENAME=\"$(date +%Y-%m-%d-%H-%M-%S)-ai-news-digest.png\"\nIMAGE_PATH=\"${EMAIL_DIGEST_DIR}/${IMAGE_FILENAME}\"\nHTML_TEMPLATE_PATH=\"${SKILL_DIR}/../references/html-template.html\"\nTEMP_EMAIL_FILE=\"${EMAIL_DIGEST_DIR}/raw_email_content.txt\"\nTEMP_HTML_FILE=\"${EMAIL_DIGEST_DIR}/final_digest.html\"\n\nmkdir -p \"${EMAIL_DIGEST_DIR}\"\n\n# --- Trap for cleanup on exit ---\ntrap \'rm -f \"${TEMP_EMAIL_FILE}\" \"${TEMP_HTML_FILE}\"\' EXIT\n\n# --- 1. Get Email Content ---\necho \"Fetching email for query: \\\"$EMAIL_QUERY\\\"...\"\nEMAIL_INFO=$(gog gmail search \"$EMAIL_QUERY\" --max 1 --json || true)\n\nEMAIL_ID=$(echo \"$EMAIL_INFO\" | jq -r \'.threads[0].id\' || true)\n\nif [ -z \"$EMAIL_ID\" ] || [ \"$EMAIL_ID\" = \"null\" ]; then\n  echo \"Error: No email found for query: \\\"$EMAIL_QUERY\\\"\" >&2\n  exit 1\nfi\n\necho \"Found email ID: ${EMAIL_ID}. Retrieving raw content...\"\nRAW_EMAIL_JSON=$(gog gmail get \"$EMAIL_ID\" --format raw --json || { echo \"Error: Failed to retrieve raw email for ID ${EMAIL_ID}.\"; exit 1; })\n\nRAW_MESSAGE_B64=$(echo \"$RAW_EMAIL_JSON\" | jq -r \'.message.raw\' || { echo \"Error: Failed to extract raw message from JSON.\"; exit 1; })\nEMAIL_BODY_DECODED=$(echo \"$RAW_MESSAGE_B64\" | base64 -d || { echo \"Error: Failed to base64 decode email body.\"; exit 1; })\n\n# Save decoded email body to a temporary file for summarization script\necho \"$EMAIL_BODY_DECODED\" > \"${TEMP_EMAIL_FILE}\"\n\n# --- 2. Summarize Content ---\necho \"Summarizing email content...\"\nSUMMARY_JSON=$(uv run \"${SUMMARIZE_SCRIPT}\" --input-file \"${TEMP_EMAIL_FILE}\" || { echo \"Error: Summarization script failed.\"; exit 1; })\n\nTLDR_SUMMARY=$(echo \"$SUMMARY_JSON\" | jq -r \'.tldr\' || true)\nMAIN_TITLE=$(echo \"$SUMMARY_JSON\" | jq -r \'.main_title\' || true)\nSECTIONS_MARKDOWN=$(echo \"$SUMMARY_JSON\" | jq -r \'.sections_markdown\' || true)\n\nif [ -z \"$TLDR_SUMMARY\" ] || [ -z \"$MAIN_TITLE\" ]; then\n  echo \"Error: Failed to extract summary data from summarization script.\" >&2\n  exit 1\nfi\n\n# Convert markdown sections to simple HTML paragraphs for embedding\n# This is a very basic markdown to HTML conversion for this context.\nSECTIONS_HTML=$(echo \"$SECTIONS_MARKDOWN\" | sed -E 's/^### (.*)/<h3>\1<\/h3>/g; s/^## (.*)/<h2>\1<\/h2>/g; s/\*\*(.*?)\*\*/<strong>\1<\/strong>/g; s/^-(.*)/<li>\1<\/li>/g; s/$/<br\/>/g')\n\n# --- 3. Generate Image ---\necho \"Generating image with prompt: \\\"${IMAGE_PROMPT}\\\"\"\nuv run \"${NANO_BANANA_PRO_SCRIPT}\" --prompt \"${IMAGE_PROMPT}\" --filename \"${IMAGE_PATH}\" --resolution 1K || { echo \"Error: Image generation failed.\"; exit 1; }\n\n# --- 4. Construct HTML Email ---\necho \"Constructing HTML email...\"\nHTML_TEMPLATE=$(cat \"${HTML_TEMPLATE_PATH}\")\n\nHTML_BODY=$(echo \"$HTML_TEMPLATE\" | \\\n  sed \"s|{{image_cid}}|${IMAGE_FILENAME}|g\" | \\\
  sed \"s|{{tldr_summary}}|${TLDR_SUMMARY}|g\" | \\\
  sed \"s|{{main_title}}|${MAIN_TITLE}|g\" | \\\
  sed \"s|{{sections_html}}|${SECTIONS_HTML}|g\")\n\n# Flatten HTML for --body-html argument\nHTML_BODY_FLATTENED=$(echo \"$HTML_BODY\" | tr -d \'\n\' | tr -s \' \')\n\n# --- 5. Send Email ---\necho \"Sending email digest to ${RECIPIENTS}...\"\nENCODED_HTML_BODY=$(echo \"$HTML_BODY_FLATTENED\" | base64 -w0)\n\ngog gmail send \\\n    --to \"${RECIPIENTS}\" \\\
    --subject \"Comprehensive AI News Digest: $(date +%Y-%m-%d)\" \\\
    --body-html \"$(echo \"$ENCODED_HTML_BODY\" | base64 -d)\" \\\
    --attach \"${IMAGE_PATH}\" || { echo \"Error: Failed to send email.\"; exit 1; }\n\necho \"[OK] Email digest sent to ${RECIPIENTS}\"\n
```

### scripts/summarize_content.py

```python
#!/usr/bin/env python3

import argparse
import sys

def summarize_text(text):
    # This is a placeholder for actual LLM summarization.
    # In a real scenario, this would call a model like Gemini.
    
    # For now, we'll return a generic, but well-structured summary template.
    tldr = "AI growth is accelerating across industries, driven by significant capital spending on infrastructure and a surge in application-layer funding for startups. This rapid expansion is intensifying market competition and bringing AI into novel applications, from enterprise solutions to professional sports analytics."
    main_title = "AI's Accelerating Investment, Fierce Competition, and Diverse Applications"
    sections = [
        {
            "title": "Massive Investment & Infrastructure Race",
            "content": "Major players like **Alphabet are significantly increasing AI infrastructure spending**, signaling a long-term commitment to foundational AI capabilities. This suggests a continued arms race in AI development, with a focus on core infrastructure to support next-generation models and services."
        },
        {
            "title": "Intensifying Competition & Ethical Scrutiny",
            "content": "The public spat between **Anthropic and OpenAI over advertising in AI products** highlights the fierce competition for market share, even as ethical and business model considerations come to the forefront. Furthermore, **xAI's antitrust accusations against OpenAI** indicate that the rapid growth of AI is attracting regulatory and legal challenges, pushing the boundaries of competitive practices."
        },
        {
            "title": "Ubiquitous Application Layer Growth",
            "content": "Beyond the tech giants, there's a **booming \"application layer\" of AI startups attracting significant funding across diverse sectors.** From **robotics in construction (Bedrock Robotics)** and **fintech compliance (Duna)** to **AI-driven manufacturing (Machina Labs)** and **real estate insights (Breezy)**, AI is being rapidly integrated into the \"real economy.\" This signals a maturing ecosystem where AI is no longer just a research topic but a practical tool solving industry-specific problems."
        },
        {
            "title": "Novel Consumer AI Engagements",
            "content": "The use of **Google DeepMind by U.S. Olympic snowboarders** demonstrates creative and high-performance applications of AI in consumer-facing areas, pushing human capabilities and refining specialized skills. This foreshadows a future where AI acts as a personal coach and performance enhancer across various fields."
        }
    ]
    
    # Convert sections to a more easily consumable format for the bash script
    sections_markdown = []
    for section in sections:
        sections_markdown.append(f"### {section['title']}\n{section['content']}")
        
    return {
        "tldr": tldr,
        "main_title": main_title,
        "sections_markdown": "\n\n".join(sections_markdown),
        "raw_summary": text # In a real scenario, this would be the actual summary from LLM
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize input text.")
    parser.add_argument("--input-file", type=str, help="Path to input text file. If not provided, reads from stdin.")
    args = parser.parse_args()

    if args.input_file:
        with open(args.input_file, 'r') as f:
            input_text = f.read()
    else:
        input_text = sys.stdin.read()

    summary_data = summarize_text(input_text)

    # Output in a format easily parsable by bash (e.g., JSON)
    import json
    print(json.dumps(summary_data))
```

