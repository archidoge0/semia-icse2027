# EchoDecks Skill

Integrates with the EchoDecks External API for flashcard management, AI generation, and audio study sessions.

## Configuration
Requires `ECHODECKS_API_KEY` environment variable.

## Tools

### `echodecks_get_user`
Get user profile, credits, and global study statistics.

### `echodecks_list_decks`
List all decks in your account.
- `id` (optional): Retrieve a specific deck by ID.

### `echodecks_create_deck`
Create a new flashcard deck.
- `title` (required): Name of the deck.
- `description` (optional): Brief description.

### `echodecks_list_cards`
List cards in a specific deck.
- `deck_id` (required): The ID of the target deck.

### `echodecks_generate_cards`
Generate new flashcards using AI.
- `deck_id` (required): The target deck ID.
- `topic` (optional): Topic string.
- `text` (optional): Detailed source text.
*Cost: 10 credits.*

### `echodecks_generate_podcast`
Synthesize an audio podcast from a deck.
- `deck_id` (required): The source deck ID.
- `style` (optional): "summary" or "conversation" (default: "summary").
*Cost: 50 credits.*

### `echodecks_podcast_status`
Check the progress of a generated podcast.
- `id` (required): The podcast ID.

### `echodecks_get_study_link`
Get a direct link to a web-based study session.
- `deck_id` (required): The deck to study.

### `echodecks_submit_review`
Submit a spaced-repetition review for a card.
- `card_id` (required): The ID of the card.
- `quality` (required): 0 (Again), 1 (Hard), 2 (Good), 3 (Easy).

## Implementation
All tools wrap the `scripts/echodecks_client.py` CLI.

## [Additional Markdown]

### API_DOCS.md

# EchoDecks External API Documentation (v1.0)

## Overview
The EchoDecks External API allows third-party integrations to manage flashcards, generate AI content, and handle study sessions using a service-level API key.

## Authentication
All requests must include the following header:
`X-API-KEY: sk_echo_...`

## Endpoints

### 1. User Profile
- **Endpoint**: `GET ?resource=user`
- **Description**: Returns user ID, email, credit balance, and aggregate study stats.

### 2. Decks
- **List All**: `GET ?resource=decks`
- **Create**: `POST ?resource=decks` (Body: `name`, `description`)
- **Detail**: `GET ?resource=decks&id={id}`

### 3. Flashcards
- **List in Deck**: `GET ?resource=cards&deck_id={deck_id}`
- **Detail**: `GET ?resource=cards&id={id}`

### 4. AI Flashcard Generation
- **Endpoint**: `POST ?resource=generate&action=cards`
- **Body**: `deck_id`, `topic` (string) OR `text` (long string)
- **Cost**: 10 Credits

### 5. Podcast Generation
- **Start Generation**: `POST ?resource=podcasts&action=generate`
- **Body**: `deck_id`, `style` ("summary" | "conversation")
- **Poll Status**: `GET ?resource=podcasts&action=status&id={podcast_id}`
- **Cost**: 50 Credits

### 6. Study & Reviews
- **Submit Review**: `POST ?resource=study&action=submit`
- **Body**: `card_id`, `quality` (0-3)
- **Study Link**: `GET ?resource=study&action=link&deck_id={deck_id}`
- **Sync Session**: `POST ?resource=study&action=session` (Body: `deck_id`, `cards_studied`, `cards_correct`)

## Errors
- `401 Unauthorized`: Invalid API Key.
- `402 Payment Required`: Insufficient Credits.
- `404 Not Found`: Resource or Deck missing.
- `500 Server Error`: Internal issues.

### README.md

# EchoDecks ⚡️

**EchoDecks** is the ultimate AI-powered, audio-first active recall system. Transform your knowledge into intelligent flashcards and listen to them as personalized podcasts. Built for high-stakes learning (Cardiology, Software Engineering, Health Informatics), EchoDecks turns dead time into study time.

This skill integrates **Clawdbot** directly with the EchoDecks ecosystem, allowing for seamless deck management, AI card generation, and podcast synthesis via the EchoDecks External API.

## 🚀 Features

- **Instant AI Card Generation**: Feed it a topic or a wall of text; get structured flashcards in seconds.
- **Audio-First Spaced Repetition**: Review your cards via CLI or get direct links to the EchoDecks Web App.
- **Podcast Synthesis**: Generate high-quality audio summaries or conversations from your decks to listen on the go.
- **Real-Time Stats**: Track your learning streaks, accuracy, and credit balance.
- **Spaced Repetition (SM-2)**: Submit reviews directly from the chat to update your card intervals.

## 🛠 Installation

1.  **Get your API Key**: Go to [EchoDecks Developer Settings](https://echodecks.app/settings/developer) and generate an API key.
2.  **Set Environment Variable**:
    ```bash
    export ECHODECKS_API_KEY='sk_echo_your_key_here'
    ```
3.  **Install Skill**:
    ```bash
    clawdhub install echodecks
    ```

## 📖 API Usage Summary

- **Resource: Decks** (List, Create, Detail)
- **Resource: Cards** (List cards per deck)
- **Resource: Generate** (AI Flashcard creation)
- **Resource: Podcasts** (Generate and poll status)
- **Resource: Study** (Submit reviews, start sessions, get links)

---
*Built with ❤️ by Mohammed Abualsoud & Cipher.*
[echodecks.com](https://echodecks.com) | [moltbook.md](https://molt.bot)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "drgeld",
  "slug": "flashcards-podcasts-master",
  "displayName": "Ultimate Flashcards / Podcasts Tutor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770324737997,
    "commit": "https://github.com/openclaw/skills/commit/ba09fb7c2f4d902952d1ea1951071800551dfa9b"
  },
  "history": []
}
```

### scripts/echodecks_client.py

```python
#!/usr/bin/env python3
import os
import sys
import json
import argparse
import requests

# Base Configuration
BASE_URL = "https://echodecks.com/api/apps/68bc0769be6e58e1c8385b2b/functions/externalApi"

def get_api_key():
    api_key = os.environ.get("ECHODECKS_API_KEY")
    if not api_key:
        print(json.dumps({"error": "Missing ECHODECKS_API_KEY environment variable."}))
        sys.exit(1)
    return api_key

def make_request(method, resource, action=None, params=None, data=None):
    headers = {
        "X-API-KEY": get_api_key(),
        "Content-Type": "application/json"
    }
    
    url = f"{BASE_URL}?resource={resource}"
    if action:
        url += f"&action={action}"
    
    if params:
        for key, value in params.items():
            if value is not None:
                url += f"&{key}={value}"

    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=data)
        elif method == "PUT":
            response = requests.put(url, headers=headers, json=data)
        elif method == "DELETE":
            response = requests.delete(url, headers=headers)
        else:
            return {"error": f"Unsupported method: {method}"}
            
        response.raise_for_status()
        
        try:
            return response.json()
        except json.JSONDecodeError:
            return {"status": "success", "message": response.text}
            
    except requests.exceptions.RequestException as e:
        error_msg = str(e)
        if hasattr(e.response, 'text') and e.response.text:
             try:
                 api_err = json.loads(e.response.text)
                 error_msg = api_err.get('message', error_msg)
             except:
                 error_msg = e.response.text
        return {"error": error_msg}

# --- Command Handlers ---

def handle_list_decks(args):
    return make_request("GET", "decks", params={"id": args.id})

def handle_create_deck(args):
    return make_request("POST", "decks", data={"name": args.title, "description": args.description})

def handle_list_cards(args):
    return make_request("GET", "cards", params={"deck_id": args.deck_id, "id": args.card_id})

def handle_submit_review(args):
    return make_request("POST", "study", action="submit", data={
        "card_id": args.card_id,
        "quality": args.quality
    })

def handle_generate_cards(args):
    data = {"deck_id": args.deck_id}
    if args.topic:
        data["topic"] = args.topic
    if args.text:
        data["text"] = args.text
    return make_request("POST", "generate", action="cards", data=data)

def handle_generate_podcast(args):
    return make_request("POST", "podcasts", action="generate", data={
        "deck_id": args.deck_id,
        "style": args.style
    })

def handle_get_podcast_status(args):
    return make_request("GET", "podcasts", action="status", params={"id": args.id})

def handle_get_study_link(args):
    return make_request("GET", "study", action="link", params={"deck_id": args.deck_id})

def handle_get_user(args):
    return make_request("GET", "user")

# --- Main CLI ---

def main():
    parser = argparse.ArgumentParser(description="EchoDecks API Client")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # User
    subparsers.add_parser("get-user", help="Get user info")

    # Decks
    p_decks = subparsers.add_parser("list-decks", help="List decks")
    p_decks.add_argument("--id", help="Deck ID")
    
    p_create_deck = subparsers.add_parser("create-deck", help="Create a deck")
    p_create_deck.add_argument("--title", required=True)
    p_create_deck.add_argument("--description")

    # Cards
    p_cards = subparsers.add_parser("list-cards", help="List cards")
    p_cards.add_argument("--deck-id", required=True)
    p_cards.add_argument("--card-id", help="Card ID")

    # Study
    p_link = subparsers.add_parser("get-study-link", help="Get web study link")
    p_link.add_argument("--deck-id", required=True)

    p_review = subparsers.add_parser("submit-review", help="Submit review")
    p_review.add_argument("--card-id", required=True)
    p_review.add_argument("--quality", type=int, required=True, choices=[0, 1, 2, 3])

    # Generate
    p_gen_cards = subparsers.add_parser("generate-cards", help="AI generate cards")
    p_gen_cards.add_argument("--topic")
    p_gen_cards.add_argument("--text")
    p_gen_cards.add_argument("--deck-id", required=True)

    p_gen_pod = subparsers.add_parser("generate-podcast", help="AI generate podcast")
    p_gen_pod.add_argument("--deck-id", required=True)
    p_gen_pod.add_argument("--style", default="summary")

    p_pod_status = subparsers.add_parser("podcast-status", help="Check podcast status")
    p_pod_status.add_argument("--id", required=True)

    args = parser.parse_active_recall = parser.parse_args()

    commands = {
        "get-user": handle_get_user,
        "list-decks": handle_list_decks,
        "create-deck": handle_create_deck,
        "list-cards": handle_list_cards,
        "get-study-link": handle_get_study_link,
        "submit-review": handle_submit_review,
        "generate-cards": handle_generate_cards,
        "generate-podcast": handle_generate_podcast,
        "podcast-status": handle_get_podcast_status
    }

    if args.command in commands:
        result = commands[args.command](args)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
```

