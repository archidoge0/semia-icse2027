---
name: tsend
description: Send files via Telegram. Example: tsend send document.pdf
---

# Telegram Sender (tsend)

Zero-config CLI tool. Install once, send forever.

## Installation

**Tip:** Try using `tsend` command first. If command not found, then install.

### Using uv (recommended)

```bash
cd <skill-path>/scripts
uv tool install -e .
```

Replace `<skill-path>` with the actual skill path.

After installation, `tsend` command is available globally.

### From source (alternative)

If you don't have uv:

```bash
cd <skill-path>/scripts
pip install -e .
```

## Just use it

```bash
tsend send document.pdf
tsend send photo.jpg --caption "Description"
tsend send image.png -c "Screenshot"

# Send multiple files
tsend send file1.pdf file2.jpg file3.png
tsend send *.pdf --caption "Documents"  # caption only goes to first file
```

### Using specific profile

```bash
tsend send file.pdf --profile mybot
tsend send photo.png -c "Description" -p picoclaw
```

That's it. No setup, no checks, no questions.

## Only if it fails (once)

```bash
tsend config set --token "YOUR_BOT_TOKEN" --chat-id "YOUR_CHAT_ID"
```

Or specify a profile:
```bash
tsend config set --profile mybot --token "TOKEN" --chat-id "CHAT_ID"
tsend config default mybot  # Set as default
```

The tool saves config to `~/.tsend/config.json`.

## Multiple Profiles

Manage multiple bots with profiles:

```bash
# List all profiles
tsend config list

# Show specific profile
tsend config show --profile mybot

# Send with specific profile
tsend send file.pdf --profile mybot
```

## Environment Variable

Set default profile via environment:
```bash
export TSEND_PROFILE=mybot
tsend send file.pdf  # Uses 'mybot' profile
```

Useful for different services (nanobot, picoclaw, etc.).

## When something's wrong

**"token invalid"** → Fix with one command:
```bash
tsend config set --token NEW_TOKEN --chat-id NEW_ID
```

No reinstall, no config file hunting.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shingwha",
  "slug": "tsend",
  "displayName": "telegram send files",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771564888341,
    "commit": "https://github.com/openclaw/skills/commit/1c8d57928000a552f5f7168f25ed9e3715f2fdf1"
  },
  "history": []
}
```

### scripts/pyproject.toml

```toml
[project]
name = "tsend"
version = "2.0.0"
description = "Telegram file sending CLI tool"
requires-python = ">=3.10"
dependencies = [
    "httpx>=0.27.0",
    "typer>=0.12.0",
]

[project.scripts]
tsend = "tsend.cli:app"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 100
target-version = "py311"
```

### scripts/tsend/__init__.py

```python
"""tsend - Telegram file sending CLI tool"""

__version__ = "2.0.0"
```

### scripts/tsend/__main__.py

```python
"""Entry point for 'uv run tsend'"""

from tsend.cli import app

if __name__ == "__main__":
    app()
```

### scripts/tsend/cli.py

```python
"""CLI interface for tsend with profile support"""

import asyncio
import sys
import typer
from pathlib import Path
from typing import Optional, List

from tsend.config import Config
from tsend.client import TelegramClient, TelegramError
from tsend.utils import get_file_type, format_bytes

# Fix Windows console encoding
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer, errors="replace")
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.buffer, errors="replace")

app = typer.Typer(help="Send files via Telegram Bot")
config_app = typer.Typer(name="config", help="Manage tsend configuration")
app.add_typer(config_app, name="config")


def get_config(profile: Optional[str] = None) -> Config:
    """Helper to get config with optional profile override"""
    return Config(profile=profile)


@app.command()
def send(
    file_paths: List[Path] = typer.Argument(..., help="Path(s) to the file(s) to send", exists=True),
    caption: Optional[str] = typer.Option(None, "--caption", "-c", help="File caption (sent with first file, max 1024 chars)"),
    token: Optional[str] = typer.Option(None, "--token", "-t", help="Override bot token"),
    chat_id: Optional[str] = typer.Option(None, "--chat-id", help="Override chat ID"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="Use specific profile"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview without sending"),
):
    """Send file(s) to Telegram"""
    config = get_config(profile)

    # Override config with CLI options (highest priority)
    token = token or config.token
    chat_id = chat_id or config.chat_id

    # Validate
    valid, error = config.validate()
    if not valid:
        typer.echo(f"❌ {error}", err=True)
        raise typer.Exit(1)

    # Validate all files exist
    missing_files = [f for f in file_paths if not f.exists()]
    if missing_files:
        for f in missing_files:
            typer.echo(f"❌ File not found: {f}", err=True)
        raise typer.Exit(1)

    total_size = sum(f.stat().st_size for f in file_paths)

    # Display preview
    typer.echo(f"📄 Files ({len(file_paths)}):")
    for i, fp in enumerate(file_paths, 1):
        typer.echo(f"   {i}. {fp.name} ({format_bytes(fp.stat().st_size)})")
    typer.echo(f"📊 Total size: {format_bytes(total_size)}")
    if caption:
        typer.echo(f"💬 Caption: {caption[:100]}{'...' if len(caption) > 100 else ''}")
    if config.active_profile_name:
        typer.echo(f"🔧 Profile: {config.active_profile_name}")
    typer.echo()

    if dry_run:
        typer.echo("🔍 Dry run mode - not sending")
        raise typer.Exit()

    # Send files
    client = TelegramClient(token, chat_id)

    async def send_files() -> None:
        success_count = 0
        errors = []

        for i, file_path in enumerate(file_paths, 1):
            file_size = file_path.stat().st_size
            file_type = get_file_type(file_path)
            # Only first file gets caption
            file_caption = caption if i == 1 else None

            typer.echo(f"📤 [{i}/{len(file_paths)}] Sending {file_path.name}...")

            try:
                if file_type == "photo":
                    result = await client.send_photo(file_path, file_caption)
                else:
                    result = await client.send_document(file_path, file_caption)

                if result.get("ok"):
                    typer.echo(f"   ✅ Sent")
                    success_count += 1
                else:
                    error_msg = result.get('description', 'Unknown error')
                    typer.echo(f"   ❌ Failed: {error_msg}", err=True)
                    errors.append(f"{file_path.name}: {error_msg}")
            except TelegramError as e:
                typer.echo(f"   ❌ Error: {e}", err=True)
                errors.append(f"{file_path.name}: {e}")

        # Summary
        typer.echo()
        if success_count == len(file_paths):
            typer.echo(f"✅ All {success_count} file(s) sent successfully!")
        elif success_count > 0:
            typer.echo(f"⚠️  {success_count}/{len(file_paths)} files sent successfully")
            typer.echo(f"❌ {len(errors)} failed:")
            for err in errors:
                typer.echo(f"   - {err}", err=True)
            raise typer.Exit(1)
        else:
            typer.echo(f"❌ All {len(file_paths)} files failed to send")
            raise typer.Exit(1)

        await client.close()

    asyncio.run(send_files())


@app.command()
def text(
    message: str = typer.Argument(..., help="Text message to send"),
    token: Optional[str] = typer.Option(None, "--token", "-t", help="Override bot token"),
    chat_id: Optional[str] = typer.Option(None, "--chat-id", help="Override chat ID"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="Use specific profile"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview without sending"),
):
    """Send a text message to Telegram"""
    config = get_config(profile)

    # Override config with CLI options (highest priority)
    token = token or config.token
    chat_id = chat_id or config.chat_id

    # Validate
    valid, error = config.validate()
    if not valid:
        typer.echo(f"❌ {error}", err=True)
        raise typer.Exit(1)

    # Display preview
    preview = message[:100] + "..." if len(message) > 100 else message
    typer.echo(f"💬 Message: {preview}")
    typer.echo(f"📏 Length: {len(message)} chars")
    if config.active_profile_name:
        typer.echo(f"🔧 Profile: {config.active_profile_name}")
    typer.echo()

    if dry_run:
        typer.echo("🔍 Dry run mode - not sending")
        raise typer.Exit()

    # Send message
    client = TelegramClient(token, chat_id)

    async def send_msg() -> None:
        try:
            typer.echo("📤 Sending...")
            result = await client.send_message(message)

            if result.get("ok"):
                typer.echo("✅ Message sent successfully!")
            else:
                typer.echo(f"❌ Failed: {result.get('description')}", err=True)
                raise typer.Exit(1)
        except TelegramError as e:
            typer.echo(f"❌ Error: {e}", err=True)
            raise typer.Exit(1)
        finally:
            await client.close()

    asyncio.run(send_msg())


@config_app.command()
def set(
    token: Optional[str] = typer.Option(None, "--token", "-t", help="Set bot token"),
    chat_id: Optional[str] = typer.Option(None, "--chat-id", help="Set chat ID"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="Profile to update"),
):
    """Set configuration values"""
    cfg = get_config(profile)

    if profile:
        typer.echo(f"🔧 Profile: {profile}")
    elif cfg.active_profile_name:
        typer.echo(f"🔧 Profile: {cfg.active_profile_name}")
    else:
        typer.echo("🔧 Profile: (default)")

    # Set values
    if token:
        cfg.set("token", token)
        typer.echo("✅ Token updated")
    if chat_id:
        cfg.set("chat_id", chat_id)
        typer.echo("✅ Chat ID updated")

    # Save if any changes
    if token or chat_id:
        cfg.save()
    else:
        typer.echo("Use --token or --chat-id to set values")


@config_app.command("show")
def config_show(
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="Show specific profile"),
):
    """Show current configuration"""
    cfg = get_config(profile)

    typer.echo("📋 Current configuration:")
    if profile:
        typer.echo(f"  Profile: {profile}")
    elif cfg.active_profile_name:
        typer.echo(f"  Profile: {cfg.active_profile_name}")
    else:
        typer.echo(f"  Profile: (default)")
    typer.echo(f"  Token: {'*' * 10 if cfg.token else '(not set)'}")
    typer.echo(f"  Chat ID: {cfg.chat_id or '(not set)'}")


@config_app.command("list")
def config_list():
    """List all profiles"""
    cfg = Config()
    profiles = cfg.profiles
    default = cfg.default_profile

    if not profiles:
        typer.echo("No profiles configured. Use 'tsend config set --profile <name> ...' to create one.")
        raise typer.Exit()

    typer.echo("📋 Available profiles:")
    for p in profiles:
        marker = " (default)" if p == default else ""
        typer.echo(f"  - {p}{marker}")


@config_app.command("default")
def config_default(
    profile: str = typer.Argument(..., help="Profile to set as default"),
):
    """Set default profile"""
    cfg = Config()
    try:
        cfg.set_default_profile(profile)
        cfg.save()
        typer.echo(f"✅ Default profile set to: {profile}")
    except ValueError as e:
        typer.echo(f"❌ {e}", err=True)
        raise typer.Exit(1)


# Backward compatibility: keep old config command (disabled to avoid conflicts)
# @app.command()
# def config_old(
#     token: Optional[str] = typer.Option(None, "--token", "-t", help="Set bot token (deprecated, use 'tsend config set')"),
#     chat_id: Optional[str] = typer.Option(None, "--chat-id", help="Set chat ID (deprecated, use 'tsend config set')"),
#     show: bool = typer.Option(False, "--show", "-s", help="Show current configuration (deprecated, use 'tsend config show')"),
# ):
    """Manage tsend configuration (deprecated, use 'tsend config <subcommand>')"""
    if show:
        config_show()
    elif token or chat_id:
        set(token=token, chat_id=chat_id)
    else:
        typer.echo("⚠️  This command is deprecated. Use 'tsend config <subcommand>' instead:")
        typer.echo("  tsend config set --token TOKEN --profile NAME")
        typer.echo("  tsend config show --profile NAME")
        typer.echo("  tsend config list")
        typer.echo("  tsend config default PROFILE_NAME")
```

### scripts/tsend/client.py

```python
"""Telegram Bot API client"""

import httpx
from pathlib import Path
from typing import Any


class TelegramClient:
    """Telegram Bot API client for sending files"""

    def __init__(self, token: str, chat_id: str):
        self.token = token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{token}"
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create async client"""
        if self._client is None:
            self._client = httpx.AsyncClient(timeout=30.0)
        return self._client

    async def close(self) -> None:
        """Close the client"""
        if self._client:
            await self._client.aclose()
            self._client = None

    async def _request(self, method: str, data: dict, files: dict | None = None) -> dict:
        """Send a request to Telegram API"""
        url = f"{self.base_url}/{method}"
        client = await self._get_client()

        try:
            if files:
                response = await client.post(url, data=data, files=files)
            else:
                response = await client.post(url, json=data)

            result = response.json()
            if not result.get("ok"):
                raise TelegramError(f"API Error: {result.get('description', 'Unknown error')}")
            return result
        except httpx.HTTPError as e:
            raise TelegramError(f"Network error: {e}")

    async def send_document(
        self,
        file_path: Path,
        caption: str | None = None,
        filename: str | None = None,
    ) -> dict:
        """Send a document file to Telegram

        Args:
            file_path: Path to the file to send
            caption: Optional caption for the file (max 1024 chars)
            filename: Optional custom filename

        Returns:
            API response data
        """
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        # Caption limit: 1024 chars
        if caption and len(caption) > 1024:
            caption = caption[:1021] + "..."

        data = {"chat_id": self.chat_id}
        if caption:
            data["caption"] = caption

        file_data = {"document": (filename or file_path.name, file_path.read_bytes())}

        return await self._request("sendDocument", data, files=file_data)

    async def send_message(
        self,
        text: str,
        parse_mode: str | None = None,
    ) -> dict:
        """Send a text message to Telegram

        Args:
            text: Message text to send
            parse_mode: Optional parse mode (HTML/Markdown)

        Returns:
            API response data
        """
        # Telegram message limit: 4096 chars
        if len(text) > 4096:
            raise ValueError(f"Message too long: {len(text)} chars (max 4096)")

        data = {"chat_id": self.chat_id, "text": text}
        if parse_mode:
            data["parse_mode"] = parse_mode

        return await self._request("sendMessage", data)

    async def send_photo(
        self,
        file_path: Path,
        caption: str | None = None,
    ) -> dict:
        """Send a photo to Telegram

        Args:
            file_path: Path to the image file
            caption: Optional caption (max 1024 chars)

        Returns:
            API response data
        """
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        # Caption limit: 1024 chars
        if caption and len(caption) > 1024:
            caption = caption[:1021] + "..."

        data = {"chat_id": self.chat_id}
        if caption:
            data["caption"] = caption

        file_data = {"photo": (file_path.name, file_path.read_bytes())}

        return await self._request("sendPhoto", data, files=file_data)

    async def get_updates(self, timeout: int = 10) -> dict:
        """Get recent updates from Telegram (for finding chat_id)

        Args:
            timeout: Long polling timeout in seconds

        Returns:
            API response data with updates list
        """
        params = {"timeout": timeout}
        client = await self._get_client()

        try:
            url = f"{self.base_url}/getUpdates"
            response = await client.get(url, params=params)
            return response.json()
        except httpx.HTTPError as e:
            raise TelegramError(f"Network error: {e}")

    async def get_me(self) -> dict:
        """Get basic information about the bot

        Returns:
            API response data with bot info
        """
        client = await self._get_client()
        try:
            url = f"{self.base_url}/getMe"
            response = await client.get(url)
            return response.json()
        except httpx.HTTPError as e:
            raise TelegramError(f"Network error: {e}")



class TelegramError(Exception):
    """Telegram API error"""
    pass
```

### scripts/tsend/config.py

```python
"""Configuration management for tsend with profile support"""

import json
import os
from pathlib import Path
from typing import Any


class Config:
    """Manages tsend configuration from ~/.tsend/config.json with profile support"""

    CONFIG_PATH = Path.home() / ".tsend" / "config.json"

    def __init__(self, profile: str | None = None):
        self._data: dict[str, Any] = {}
        self._active_profile: str | None = profile or os.getenv("TSEND_PROFILE")
        self._load()

    def _load(self) -> None:
        """Load configuration from file"""
        if self.CONFIG_PATH.exists():
            with open(self.CONFIG_PATH, "r", encoding="utf-8") as f:
                self._data = json.load(f)

    def save(self) -> None:
        """Save configuration to file"""
        self.CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(self.CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value from current profile"""
        profile_name = self._active_profile or self._data.get("default", "default")
        profiles = self._data.get("profiles", {})
        profile_data = profiles.get(profile_name, {})
        return profile_data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value in current profile"""
        profile_name = self._active_profile or self._data.get("default", "default")
        if "profiles" not in self._data:
            self._data["profiles"] = {}
        if profile_name not in self._data["profiles"]:
            self._data["profiles"][profile_name] = {}
        self._data["profiles"][profile_name][key] = value

    @property
    def token(self) -> str | None:
        # Priority: env var > profile config
        return os.getenv("TSEND_TOKEN") or self.get("token")

    @property
    def chat_id(self) -> str | None:
        # Priority: env var > profile config
        return os.getenv("TSEND_CHAT_ID") or self.get("chat_id")

    @property
    def profiles(self) -> list[str]:
        """List available profiles"""
        if "profiles" not in self._data:
            return []
        return list(self._data["profiles"].keys())

    @property
    def default_profile(self) -> str | None:
        """Get the default profile name"""
        return self._data.get("default")

    def set_default_profile(self, profile: str) -> None:
        """Set the default profile"""
        if profile and profile in self.profiles:
            self._data["default"] = profile
        else:
            raise ValueError(f"Profile '{profile}' does not exist")

    @property
    def active_profile_name(self) -> str | None:
        """Get the name of the currently active profile"""
        return self._active_profile or self.default_profile

    def validate(self) -> tuple[bool, str]:
        """Validate required configuration"""
        if not self.token:
            return False, "Token not configured. Run: tsend config --token YOUR_TOKEN [--profile PROFILE_NAME]"
        if not self.chat_id:
            return False, "Chat ID not configured. Run: tsend config --chat-id YOUR_CHAT_ID [--profile PROFILE_NAME]"
        return True, ""
```

### scripts/tsend/utils.py

```python
"""Utility functions for tsend"""

from pathlib import Path


def get_file_type(file_path: Path) -> str:
    """Determine file type for Telegram sending

    Args:
        file_path: Path to the file

    Returns:
        'photo' for images, 'document' for other files
    """
    # Image extensions that Telegram treats as photos
    photo_extensions = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"}

    if file_path.suffix.lower() in photo_extensions:
        return "photo"
    return "document"


def format_bytes(size: int) -> str:
    """Format bytes to human readable string"""
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"
```

