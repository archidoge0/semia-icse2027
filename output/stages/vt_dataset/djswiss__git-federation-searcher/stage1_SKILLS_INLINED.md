---
name: git-federation-searcher
description: Search across multiple self-hosted Git instances including Gitea, Forgejo, GitLab, and Codeberg. Aggregates search results from Codeberg.org, Gitea.com, OpenDev, NotABug, and Gitdab. Supports API-based search with fallback to web search via SearXNG. Allows adding custom private instances with API token support.
---

# Git Federation Searcher

Search across multiple self-hosted Git instances in parallel.

## Overview

This tool searches across various Git hosting platforms (not just GitHub/GitLab) including:
- Codeberg
- Gitea.com
- NotABug
- Gitdab
- Self-hosted instances

## Features

- **Multi-Instance Search**: Search 5+ instances at once
- **Auto-Discovery**: Detects if instances are reachable
- **Add Custom Instances**: Add your own Gitea/GitLab instances
- **Fallback to Web**: Uses SearXNG if API search fails
- **Type Detection**: Auto-detects Gitea vs GitLab vs Forgejo
- **Results by Stars**: Sorted by popularity

## Default Instances

| Instance | Type | URL |
|----------|------|-----|
| Codeberg | Gitea | https://codeberg.org |
| Gitea.com | Gitea | https://gitea.com |
| OpenDev | Gitea | https://opendev.org |
| NotABug | Gogs | https://notabug.org |
| Gitdab | Forgejo | https://gitdab.com |

## Usage

### Command Line

```bash
# Search all instances
python3 git_federation_searcher.py "whisper"

# List configured instances
python3 git_federation_searcher.py --list

# Add custom instance
python3 git_federation_searcher.py --add MyGitea https://git.example.com gitea

# Remove instance
python3 git_federation_searcher.py --remove MyGitea
```

### Telegram Bot

```
/gitsearch whisper              # Search all instances
/gitinstances                   # List all configured
/gitadd Name URL Type           # Add custom instance
```

## Supported Git Types

| Type | API | Notes |
|------|-----|-------|
| Gitea | ✅ Full | Best support |
| Forgejo | ✅ Full | Gitea fork, same API |
| GitLab | ✅ Full | Uses v4 API |
| Gogs | ✅ Partial | Basic search only |

## Requirements

- Python 3.7+
- curl (for API calls)
- (Optional) SearXNG for web fallback

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "djswiss",
  "slug": "git-federation-searcher",
  "displayName": "Git Federation Searcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771854293187,
    "commit": "https://github.com/openclaw/skills/commit/3406e66be4df1e3888e93b940e02c36190f1ff84"
  },
  "history": []
}
```

### git_federation_searcher.py

```python
#!/usr/bin/env python3
"""
Git Federation Searcher
Searches across multiple self-hosted Git instances

Usage:
    /gitsearch [query]              - Search all configured instances
    /gitinstances                   - List configured Git instances
    /gitadd [name] [url] [type]     - Add a Git instance
"""

import json
import subprocess
import asyncio
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from urllib.parse import urljoin, quote

# Data storage
SKILL_DIR = Path("/root/.openclaw/workspace/skills/git-federation-searcher")
CONFIG_FILE = SKILL_DIR / "instances.json"
CACHE_FILE = SKILL_DIR / "search_cache.json"

@dataclass
class GitInstance:
    """Represents a Git instance"""
    name: str
    url: str
    type: str  # gitea, forgejo, gitlab, gogs, sourcehut
    enabled: bool = True
    api_token: str = ""
    search_api: str = "/api/v1/repos/search"
    added_at: str = ""
    
    def __post_init__(self):
        if not self.added_at:
            from datetime import datetime
            self.added_at = datetime.now().isoformat()


# Default instances (well-known public ones)
DEFAULT_INSTANCES = {
    "codeberg": GitInstance(
        name="Codeberg",
        url="https://codeberg.org",
        type="gitea",
        search_api="/api/v1/repos/search"
    ),
    "gitea_com": GitInstance(
        name="Gitea.com",
        url="https://gitea.com",
        type="gitea",
        search_api="/api/v1/repos/search"
    ),
    "opendev": GitInstance(
        name="OpenDev",
        url="https://opendev.org",
        type="gitea",
        search_api="/api/v1/repos/search"
    ),
    "notabug": GitInstance(
        name="NotABug",
        url="https://notabug.org",
        type="gogs",
        search_api="/api/v1/repos/search"
    ),
    "gitdab": GitInstance(
        name="Gitdab",
        url="https://gitdab.com",
        type="forgejo",
        search_api="/api/v1/repos/search"
    ),
}


class GitFederationSearcher:
    """Searches across multiple Git instances"""
    
    def __init__(self):
        self.instances: Dict[str, GitInstance] = {}
        self.load_config()
    
    def load_config(self):
        """Load configured instances"""
        if CONFIG_FILE.exists():
            try:
                with open(CONFIG_FILE, 'r') as f:
                    data = json.load(f)
                    for name, inst_data in data.items():
                        self.instances[name] = GitInstance(**inst_data)
            except:
                self.instances = dict(DEFAULT_INSTANCES)
        else:
            self.instances = dict(DEFAULT_INSTANCES)
            self.save_config()
    
    def save_config(self):
        """Save configured instances"""
        SKILL_DIR.mkdir(parents=True, exist_ok=True)
        data = {name: asdict(inst) for name, inst in self.instances.items()}
        with open(CONFIG_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_instance(self, name: str, url: str, inst_type: str = "gitea", api_token: str = "") -> bool:
        """Add a new Git instance"""
        # Remove trailing slash
        url = url.rstrip('/')
        
        # Detect type from URL if not specified
        if inst_type == "auto":
            inst_type = self._detect_type(url)
        
        instance = GitInstance(
            name=name,
            url=url,
            type=inst_type,
            api_token=api_token
        )
        
        # Test connection
        if self._test_instance(instance):
            self.instances[name.lower().replace(" ", "_")] = instance
            self.save_config()
            return True
        return False
    
    def _detect_type(self, url: str) -> str:
        """Try to detect Git instance type"""
        try:
            result = subprocess.run(
                ["curl", "-s", "-m", "5", f"{url}/api/v1/version"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                data = json.loads(result.stdout)
                if "version" in data:
                    return "gitea"  # Both Gitea and Forgejo use same API
        except:
            pass
        
        # Try GitLab
        try:
            result = subprocess.run(
                ["curl", "-s", "-m", "5", f"{url}/api/v4/version"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return "gitlab"
        except:
            pass
        
        return "gitea"  # Default
    
    def _test_instance(self, instance: GitInstance) -> bool:
        """Test if instance is reachable"""
        try:
            result = subprocess.run(
                ["curl", "-s", "-m", "5", "-o", "/dev/null", "-w", "%{http_code}", 
                 f"{instance.url}/api/v1/version"],
                capture_output=True,
                text=True
            )
            return result.stdout.strip() in ["200", "401", "403"]
        except:
            return False
    
    def search_instance(self, instance: GitInstance, query: str, limit: int = 10) -> List[dict]:
        """Search a single instance"""
        results = []
        
        if not instance.enabled:
            return results
        
        try:
            if instance.type in ["gitea", "forgejo", "gogs"]:
                # Gitea/Forgejo/Gogs API
                encoded_query = quote(query)
                url = f"{instance.url}{instance.search_api}?q={encoded_query}&limit={limit}"
                
                if instance.api_token:
                    url += f"&access_token={instance.api_token}"
                
                result = subprocess.run(
                    ["curl", "-s", "-m", "10", url],
                    capture_output=True,
                    text=True
                )
                
                if result.returncode == 0:
                    data = json.loads(result.stdout)
                    repos = data.get("data", []) if "data" in data else data
                    
                    for repo in repos[:limit]:
                        results.append({
                            "name": repo.get("full_name", repo.get("name")),
                            "url": repo.get("html_url", repo.get("url")),
                            "description": repo.get("description", "")[:100],
                            "stars": repo.get("stars_count", 0),
                            "forks": repo.get("forks_count", 0),
                            "language": repo.get("language", "-"),
                            "instance": instance.name,
                            "type": instance.type,
                            "updated": repo.get("updated_at", "")[:10]
                        })
            
            elif instance.type == "gitlab":
                # GitLab API
                encoded_query = quote(query)
                url = f"{instance.url}/api/v4/projects?search={encoded_query}&per_page={limit}"
                
                if instance.api_token:
                    url += f"&private_token={instance.api_token}"
                
                result = subprocess.run(
                    ["curl", "-s", "-m", "10", url],
                    capture_output=True,
                    text=True
                )
                
                if result.returncode == 0:
                    repos = json.loads(result.stdout)
                    
                    for repo in repos[:limit]:
                        results.append({
                            "name": repo.get("path_with_namespace"),
                            "url": repo.get("web_url"),
                            "description": repo.get("description", "")[:100],
                            "stars": repo.get("star_count", 0),
                            "forks": repo.get("forks_count", 0),
                            "language": repo.get("language", "-"),
                            "instance": instance.name,
                            "type": instance.type,
                            "updated": repo.get("last_activity_at", "")[:10]
                        })
        
        except Exception as e:
            results.append({
                "error": str(e),
                "instance": instance.name
            })
        
        return results
    
    def search_all(self, query: str, limit_per_instance: int = 5) -> Tuple[List[dict], dict]:
        """Search all enabled instances"""
        all_results = []
        stats = {"total": 0, "by_instance": {}, "errors": []}
        
        for name, instance in self.instances.items():
            if not instance.enabled:
                continue
            
            results = self.search_instance(instance, query, limit_per_instance)
            
            if results and "error" not in results[0]:
                all_results.extend(results)
                stats["by_instance"][instance.name] = len(results)
                stats["total"] += len(results)
            elif results:
                stats["errors"].append(f"{instance.name}: {results[0].get('error')}")
        
        # Sort by stars
        all_results.sort(key=lambda x: x.get("stars", 0), reverse=True)
        
        return all_results, stats
    
    def search_with_fallback(self, query: str) -> List[dict]:
        """Search instances, fall back to web search"""
        results, stats = self.search_all(query)
        
        # If no results from instances, try web search
        if not results:
            web_results = self._web_search(query)
            return [{"web_results": web_results}]
        
        return results
    
    def _web_search(self, query: str) -> List[dict]:
        """Fallback web search via SearXNG"""
        results = []
        
        try:
            search_query = f"site:codeberg.org OR site:gitea.com OR site:notabug.org {query}"
            cmd = f'SEARXNG_URL=http://127.0.0.1:8080 python3 /root/.openclaw/workspace/skills/searxng-bangs/scripts/search.py "{search_query}" --num 10'
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                for res in data.get("results", []):
                    # Determine instance from URL
                    url = res["url"]
                    instance = "unknown"
                    if "codeberg.org" in url:
                        instance = "Codeberg"
                    elif "gitea.com" in url:
                        instance = "Gitea.com"
                    elif "notabug.org" in url:
                        instance = "NotABug"
                    elif "gitdab.com" in url:
                        instance = "Gitdab"
                    
                    results.append({
                        "name": res["title"],
                        "url": res["url"],
                        "description": res["content"][:100],
                        "instance": instance,
                        "type": "web_search"
                    })
        except:
            pass
        
        return results
    
    def list_instances(self) -> List[dict]:
        """List all configured instances"""
        result = []
        for name, inst in self.instances.items():
            result.append({
                "name": inst.name,
                "url": inst.url,
                "type": inst.type,
                "enabled": inst.enabled,
                "status": "✅" if self._test_instance(inst) else "❌"
            })
        return result
    
    def enable_instance(self, name: str) -> bool:
        """Enable an instance"""
        if name in self.instances:
            self.instances[name].enabled = True
            self.save_config()
            return True
        return False
    
    def disable_instance(self, name: str) -> bool:
        """Disable an instance"""
        if name in self.instances:
            self.instances[name].enabled = False
            self.save_config()
            return True
        return False
    
    def remove_instance(self, name: str) -> bool:
        """Remove an instance"""
        if name in self.instances and name not in DEFAULT_INSTANCES:
            del self.instances[name]
            self.save_config()
            return True
        return False


def format_search_results(results: List[dict], query: str) -> str:
    """Format results for display"""
    text = f"🔍 **Git-Suche: \"{query}\"**\n\n"
    
    # Group by instance
    by_instance = {}
    for r in results:
        if "error" in r:
            continue
        inst = r.get("instance", "Unknown")
        if inst not in by_instance:
            by_instance[inst] = []
        by_instance[inst].append(r)
    
    # Format each instance
    for instance, repos in by_instance.items():
        text += f"📦 **{instance}** ({len(repos)} Ergebnisse)\n"
        
        for i, repo in enumerate(repos[:3], 1):  # Max 3 per instance
            text += f"  {i}. [{repo['name']}]({repo['url']})\n"
            if repo.get('description'):
                text += f"     _{repo['description'][:60]}..._\n"
            text += f"     ⭐ {repo.get('stars', 0)} | 🍴 {repo.get('forks', 0)} | {repo.get('language', '-')}\n\n"
    
    return text


# Command line interface
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Git Federation Searcher")
    parser.add_argument("query", nargs="?", help="Search query")
    parser.add_argument("--list", "-l", action="store_true", help="List instances")
    parser.add_argument("--add", nargs=3, metavar=("NAME", "URL", "TYPE"), 
                       help="Add instance: name url type")
    parser.add_argument("--remove", help="Remove instance")
    parser.add_argument("--disable", help="Disable instance")
    parser.add_argument("--enable", help="Enable instance")
    parser.add_argument("--limit", "-n", type=int, default=5, help="Results per instance")
    
    args = parser.parse_args()
    
    searcher = GitFederationSearcher()
    
    if args.list:
        instances = searcher.list_instances()
        print("🌍 Konfigurierte Git-Instanzen:\n")
        for inst in instances:
            status = "✅" if inst["enabled"] else "❌"
            print(f"{status} {inst['name']} ({inst['type']})")
            print(f"   URL: {inst['url']}")
            print(f"   Erreichbar: {inst['status']}\n")
    
    elif args.add:
        name, url, inst_type = args.add
        if searcher.add_instance(name, url, inst_type):
            print(f"✅ Instanz '{name}' hinzugefügt!")
        else:
            print(f"❌ Konnte Instanz '{name}' nicht erreichen")
    
    elif args.remove:
        if searcher.remove_instance(args.remove):
            print(f"✅ Instanz '{args.remove}' entfernt")
        else:
            print(f"❌ Konnte '{args.remove}' nicht entfernen (oder ist Standard)")
    
    elif args.disable:
        if searcher.disable_instance(args.disable):
            print(f"✅ Instanz '{args.disable}' deaktiviert")
        else:
            print(f"❌ Instanz nicht gefunden")
    
    elif args.enable:
        if searcher.enable_instance(args.enable):
            print(f"✅ Instanz '{args.enable}' aktiviert")
        else:
            print(f"❌ Instanz nicht gefunden")
    
    elif args.query:
        results, stats = searcher.search_all(args.query, args.limit)
        
        if results:
            print(format_search_results(results, args.query))
            print(f"\n📊 {stats['total']} Ergebnisse aus {len(stats['by_instance'])} Instanzen")
        else:
            print(f"❌ Keine Ergebnisse für '{args.query}'")
            print("\nVersuche Web-Suche...")
            web = searcher._web_search(args.query)
            if web:
                print(f"🌐 {len(web)} Web-Ergebnisse gefunden")
                for r in web[:3]:
                    print(f"  • {r['name']}")
                    print(f"    {r['url']}\n")
    
    else:
        parser.print_help()
```

### git_search_commands.py

```python
#!/usr/bin/env python3
"""
Telegram Commands für Git Federation Searcher
"""

import sys
from telegram import Update
from telegram.ext import ContextTypes, CommandHandler

sys.path.insert(0, '/root/.openclaw/workspace/skills/git-federation-searcher')
from git_federation_searcher import GitFederationSearcher, format_search_results


class GitSearchCommandHandler:
    """Telegram Commands für Git Federation Search"""
    
    def __init__(self):
        self.searcher = GitFederationSearcher()
    
    async def gitsearch_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """/gitsearch [query] - Suche in Git-Instanzen"""
        if not context.args:
            await update.message.reply_text(
                "🔍 **Git-Federation Suche**\n\n"
                "Nutzung:\n"
                "`/gitsearch whisper`\n"
                "`/gitsearch python telegram bot`\n\n"
                "Untersucht:\n"
                "• Codeberg.org\n"
                "• Gitea.com\n"
                "• NotABug.org\n"
                "• Gitdab.com\n\n"
                "Weitere:\n"
                "`/gitinstances` - Alle Instanzen\n"
                "`/gitadd Name URL Typ` - Instanz hinzufügen",
                parse_mode='Markdown'
            )
            return
        
        query = " ".join(context.args)
        processing = await update.message.reply_text(f"🔍 Suche nach \"{query}\" in Git-Instanzen...")
        
        try:
            results, stats = self.searcher.search_all(query, limit_per_instance=5)
            
            if results:
                text = format_search_results(results, query)
                text += f"\n📊 **{stats['total']} Ergebnisse** aus {len(stats['by_instance'])} Instanzen"
                
                await processing.edit_text(text, parse_mode='Markdown', disable_web_page_preview=True)
            else:
                # Fallback to web search
                await processing.edit_text("🌐 Keine API-Ergebnisse, versuche Web-Suche...")
                web_results = self.searcher._web_search(query)
                
                if web_results:
                    text = f"🌐 **Web-Ergebnisse für \"{query}\"**\n\n"
                    for r in web_results[:5]:
                        text += f"• [{r['name']}]({r['url']})\n"
                        text += f"  _{r.get('description', 'Keine Beschreibung')[:80]}..._\n\n"
                    
                    await processing.edit_text(text, parse_mode='Markdown', disable_web_page_preview=True)
                else:
                    await processing.edit_text(f"❌ Keine Ergebnisse für \"{query}\"")
                    
        except Exception as e:
            await processing.edit_text(f"❌ Fehler: {str(e)}")
    
    async def gitinstances_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """/gitinstances - Liste alle Git-Instanzen"""
        try:
            instances = self.searcher.list_instances()
            
            text = "🌍 **Git-Instanzen**\n\n"
            
            for inst in instances:
                status = "✅" if inst["enabled"] else "❌"
                reachable = inst["status"]
                text += f"{status} **{inst['name']}** ({inst['type']})\n"
                text += f"   `{inst['url']}`\n"
                text += f"   Erreichbar: {reachable}\n\n"
            
            text += "💡 `/gitadd Name URL Typ` um neue hinzuzufügen"
            
            await update.message.reply_text(text, parse_mode='Markdown')
            
        except Exception as e:
            await update.message.reply_text(f"❌ Fehler: {str(e)}")
    
    async def gitadd_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """/gitadd [name] [url] [type] - Füge Git-Instanz hinzu"""
        if len(context.args) < 3:
            await update.message.reply_text(
                "➕ **Git-Instanz hinzufügen**\n\n"
                "Nutzung:\n"
                "`/gitadd MyGitea https://git.example.com gitea`\n"
                "`/gitadd WorkGit https://gitlab.company.com gitlab`\n\n"
                "Typen: `gitea`, `gitlab`, `forgejo`",
                parse_mode='Markdown'
            )
            return
        
        name, url, inst_type = context.args[0], context.args[1], context.args[2]
        processing = await update.message.reply_text(f"➕ Teste {name}...")
        
        try:
            if self.searcher.add_instance(name, url, inst_type):
                await processing.edit_text(f"✅ Instanz '{name}' hinzugefügt!\n\nURL: {url}\nTyp: {inst_type}")
            else:
                await processing.edit_text(f"❌ Konnte '{name}' nicht erreichen.\nPrüfe URL und API-Verfügbarkeit.")
        except Exception as e:
            await processing.edit_text(f"❌ Fehler: {str(e)}")


def get_gitsearch_handlers():
    """Gibt alle Handler zurück"""
    handler = GitSearchCommandHandler()
    
    return [
        CommandHandler('gitsearch', handler.gitsearch_command),
        CommandHandler('gitinstances', handler.gitinstances_command),
        CommandHandler('gitadd', handler.gitadd_command),
    ]
```

### instances.json

```json
{
  "codeberg": {
    "name": "Codeberg",
    "url": "https://codeberg.org",
    "type": "gitea",
    "enabled": true,
    "api_token": "",
    "search_api": "/api/v1/repos/search",
    "added_at": "2026-02-23T14:34:30.060574"
  },
  "gitea_com": {
    "name": "Gitea.com",
    "url": "https://gitea.com",
    "type": "gitea",
    "enabled": true,
    "api_token": "",
    "search_api": "/api/v1/repos/search",
    "added_at": "2026-02-23T14:34:30.060602"
  },
  "opendev": {
    "name": "OpenDev",
    "url": "https://opendev.org",
    "type": "gitea",
    "enabled": true,
    "api_token": "",
    "search_api": "/api/v1/repos/search",
    "added_at": "2026-02-23T14:34:30.060607"
  },
  "notabug": {
    "name": "NotABug",
    "url": "https://notabug.org",
    "type": "gogs",
    "enabled": true,
    "api_token": "",
    "search_api": "/api/v1/repos/search",
    "added_at": "2026-02-23T14:34:30.060610"
  },
  "gitdab": {
    "name": "Gitdab",
    "url": "https://gitdab.com",
    "type": "forgejo",
    "enabled": true,
    "api_token": "",
    "search_api": "/api/v1/repos/search",
    "added_at": "2026-02-23T14:34:30.060614"
  }
}
```

### requirements.txt

```text
# Git Federation Searcher
# No external dependencies - uses Python standard library
```

