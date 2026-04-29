---
name: addis-assistant
description: Provides Speech-to-Text (STT) and text Translation using the Addis Assistant API (api.addisassistant.com). Use when the user needs to convert an audio file to text (specifically Amharic), or translate text between languages (e.g., Amharic to English). Requires 'x-api-key'.
---

# Addis Assistant

## Overview

This skill enables the use of the Addis Assistant API for both Speech-to-Text (STT) and text Translation.

## Using This Skill

This skill provides two primary functions:

1.  **Speech-to-Text (STT):** Convert an audio file (e.g., Amharic) into text.
2.  **Translation:** Translate text from a source language to a target language.

### Authentication

Both functions require an `x-api-key`. This key should be provided as an argument to the respective scripts.

### STT Function

-   **Endpoint:** `api.addisassistant.com/api/v2/stt`
-   **Method:** `POST`
-   **Parameters:**
    -   `audio`: Path to the audio file (e.g., `"@/path/to/file"`)
    -   `request_data`: JSON string with `"language_code": "am"` (Amharic is the default and only supported language for now).

### Translation Function

-   **Endpoint:** `api.addisassistant.com/api/v1/translate`
-   **Method:** `POST`
-   **Parameters:**
    -   `text`: The text to be translated.
    -   `source_language`: The language of the input text (e.g., `"am"`).
    -   `target_language`: The language to translate the text into (e.g., `"en"`).

## Resources

This skill includes `scripts/` for direct execution and `references/` for API details.

### scripts/

-   `stt.py`: Python script for Speech-to-Text.
-   `translate.py`: Python script for text Translation.

### references/

-   `api_spec.md`: Detailed API specifications and curl examples.

## [Additional Markdown]

### references/api_spec.md

# Addis Assistant API Specifications

## Speech-to-Text (STT) API

**Endpoint:** `api.addisassistant.com/api/v2/stt`
**Method:** `POST`

```bash
curl --location 'api.addisassistant.com/api/v2/stt' \
 --header 'x-api-key: Your-api-key' \
 --form 'audio=@"/path/to/file.wav"' \
 --form 'request_data="{ \"language_code\": \"am\" }"'
```

**Parameters:**
- `x-api-key`: Your API key for authentication.
- `audio`: Path to the audio file (e.g., `"@/path/to/file.wav"`). Ensure the path is correctly escaped.
- `request_data`: JSON string containing `language_code` (e.g., `"am"` for Amharic).

## Translation API

**Endpoint:** `api.addisassistant.com/api/v1/translate`
**Method:** `POST`

```bash
curl --location 'api.addisassistant.com/api/v1/translate' \
 --header 'Content-Type: application/json' \
 --header 'x-api-key: Your-api-key' \
 --data '{"text": "ገበሬው ማሳውን ዘወትር ይጎበኛል", "source_language": "am", "target_language": "en"}'
```

**Parameters:**
- `x-api-key`: Your API key for authentication.
- `text`: The text string to be translated.
- `source_language`: The language code of the input text (e.g., `"am"`).
- `target_language`: The language code for the desired translation (e.g., `"en"`).
- `Content-Type`: Must be `application/json`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dagmawibabi",
  "slug": "addis-assistant-stt",
  "displayName": "Addis Assistant",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769950173849,
    "commit": "https://github.com/clawdbot/skills/commit/176196e332cfbc3cc856ea06b941cc2d51d956d6"
  },
  "history": []
}
```

### scripts/stt.py

```python

import sys
import subprocess
import json

def run_stt(api_key, audio_file_path, language_code="am"):
    """
    Performs Speech-to-Text using the Addis Assistant API.

    Args:
        api_key (str): Your x-api-key for the Addis Assistant API.
        audio_file_path (str): The path to the audio file to transcribe.
        language_code (str, optional): The language code for transcription. Defaults to "am".
    """
    if not api_key:
        print("Error: x-api-key is required.")
        sys.exit(1)
    if not audio_file_path:
        print("Error: Audio file path is required.")
        sys.exit(1)

    request_data = json.dumps({"language_code": language_code})

    command = [
        "curl",
        "--location",
        "api.addisassistant.com/api/v2/stt",
        "--header",
        f"x-api-key: {api_key}",
        "--form",
        f"audio=@{audio_file_path}",
        "--form",
        f"request_data={request_data}"
    ]

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error during STT API call: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: curl command not found. Please ensure curl is installed and in your PATH.")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 stt.py <x-api-key> <audio_file_path> [language_code]")
        sys.exit(1)

    api_key = sys.argv[1]
    audio_file_path = sys.argv[2]
    language_code = sys.argv[3] if len(sys.argv) > 3 else "am"

    run_stt(api_key, audio_file_path, language_code)
```

### scripts/translate.py

```python

import sys
import subprocess
import json

def run_translate(api_key, text, source_language, target_language):
    """
    Performs text translation using the Addis Assistant API.

    Args:
        api_key (str): Your x-api-key for the Addis Assistant API.
        text (str): The text to be translated.
        source_language (str): The language of the input text (e.g., "am").
        target_language (str): The language to translate the text into (e.g., "en").
    """
    if not api_key:
        print("Error: x-api-key is required.")
        sys.exit(1)
    if not text:
        print("Error: Text to translate is required.")
        sys.exit(1)
    if not source_language:
        print("Error: Source language is required.")
        sys.exit(1)
    if not target_language:
        print("Error: Target language is required.")
        sys.exit(1)

    data = json.dumps({
        "text": text,
        "source_language": source_language,
        "target_language": target_language
    })

    command = [
        "curl",
        "--location",
        "api.addisassistant.com/api/v1/translate",
        "--header",
        "Content-Type: application/json",
        "--header",
        f"x-api-key: {api_key}",
        "--data",
        data
    ]

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error during Translation API call: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: curl command not found. Please ensure curl is installed and in your PATH.")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python3 translate.py <x-api-key> <text> <source_language> <target_language>")
        sys.exit(1)

    api_key = sys.argv[1]
    text = sys.argv[2]
    source_language = sys.argv[3]
    target_language = sys.argv[4]

    run_translate(api_key, text, source_language, target_language)
```

