---
name: mcp-server-discovery
description: Discover, search, and manage MCP (Model Context Protocol) servers. Use when the user needs to find MCP servers, get server information, generate MCP client configurations, or work with the MCP ecosystem. Triggers on queries about MCP servers, Model Context Protocol, server discovery, or MCP configuration.
---

# MCP Server Discovery

This skill helps you discover and manage MCP (Model Context Protocol) servers.

## What is MCP?

Model Context Protocol (MCP) is an open standard that enables AI systems to connect with external data sources and tools. It provides a standardized way for AI assistants to access files, databases, APIs, and other resources.

## Available Commands

Use the `scripts/mcp_discover.py` script for all MCP operations:

### List Available Servers

```bash
python3 scripts/mcp_discover.py list
```

Filter by category:
```bash
python3 scripts/mcp_discover.py list --category database
```

Categories: filesystem, dev, database, web, search, memory

### Search for Servers

```bash
python3 scripts/mcp_discover.py search --query "database"
```

### Get Server Details

```bash
python3 scripts/mcp_discover.py info --name postgres
```

### Generate MCP Client Configuration

```bash
python3 scripts/mcp_discover.py config --servers "filesystem,github,memory"
```

## Common Workflows

### Setting up a new MCP client

1. List available servers to see options
2. Select the servers you need
3. Generate configuration with those servers
4. Save the output to your MCP client's config file

### Finding the right server

1. Use `search` with keywords related to your need
2. Use `info` to get detailed information about a specific server
3. Check the install command and URL for setup instructions

## Server Categories

- **filesystem**: File system access and management
- **dev**: Development tools and integrations (GitHub, etc.)
- **database**: Database connections (PostgreSQL, SQLite)
- **web**: Web scraping and content fetching
- **search**: Search engine integrations
- **memory**: Persistent memory and knowledge graph

## JSON Output

All commands support `--json` flag for programmatic use:

```bash
python3 scripts/mcp_discover.py list --json
```

## [Additional Markdown]

### README.md

# MCP Server Discovery Skill

快速发现和管理 MCP (Model Context Protocol) 服务器的 OpenClaw 技能。

## 功能

- 🔍 发现官方和社区 MCP 服务器
- 🔎 按类别和关键词搜索
- 📋 获取服务器详细信息和安装指南
- ⚙️ 生成 MCP 客户端配置文件

## 安装

```bash
# 通过 ClawHub 安装
openclaw skills install mcp-server-discovery
```

## 使用

### 列出所有服务器
```bash
python3 scripts/mcp_discover.py list
```

### 搜索服务器
```bash
python3 scripts/mcp_discover.py search --query "database"
```

### 获取服务器详情
```bash
python3 scripts/mcp_discover.py info --name postgres
```

### 生成配置
```bash
python3 scripts/mcp_discover.py config --servers "filesystem,memory,fetch"
```

## 服务器类别

- **filesystem** - 文件系统访问
- **dev** - 开发工具 (GitHub 等)
- **database** - 数据库 (PostgreSQL, SQLite)
- **web** - 网页抓取和内容获取
- **search** - 搜索引擎集成
- **memory** - 持久化记忆和知识图谱

## 示例配置

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

## 相关链接

- [MCP 官方文档](https://modelcontextprotocol.io/)
- [官方服务器仓库](https://github.com/modelcontextprotocol/servers)
- [Awesome MCP Servers](https://github.com/appcypher/awesome-mcp-servers)

## License

MIT

### references/registry.md

# MCP Server Registry Reference

## Official MCP Servers

Maintained by the Model Context Protocol team at Anthropic.

### Filesystem
- **Name**: filesystem
- **Description**: Secure file system access with configurable permissions
- **Install**: `npx -y @modelcontextprotocol/server-filesystem`
- **Use case**: Allow AI to read/write files within allowed directories

### GitHub
- **Name**: github
- **Description**: GitHub API integration for repository management
- **Install**: `npx -y @modelcontextprotocol/server-github`
- **Use case**: Search repos, create PRs, manage issues
- **Requires**: GITHUB_TOKEN environment variable

### PostgreSQL
- **Name**: postgres
- **Description**: PostgreSQL database integration with schema inspection
- **Install**: `npx -y @modelcontextprotocol/server-postgres`
- **Use case**: Query databases, inspect schemas

### SQLite
- **Name**: sqlite
- **Description**: SQLite database operations and querying
- **Install**: `npx -y @modelcontextprotocol/server-sqlite`
- **Use case**: Local database operations

### Puppeteer
- **Name**: puppeteer
- **Description**: Web scraping and browser automation
- **Install**: `npx -y @modelcontextprotocol/server-puppeteer`
- **Use case**: Screenshot web pages, extract content

### Brave Search
- **Name**: brave-search
- **Description**: Brave Search API integration
- **Install**: `npx -y @modelcontextprotocol/server-brave-search`
- **Use case**: Web search without API key requirements

### Fetch
- **Name**: fetch
- **Description**: Web content fetching and processing
- **Install**: `npx -y @modelcontextprotocol/server-fetch`
- **Use case**: Fetch and process web content

### Memory
- **Name**: memory
- **Description**: Knowledge graph-based persistent memory
- **Install**: `npx -y @modelcontextprotocol/server-memory`
- **Use case**: Store and recall information across sessions

## Community MCP Servers

Third-party servers extending MCP capabilities.

### Notable Categories
- **Cloud**: AWS, GCP, Azure integrations
- **Communication**: Slack, Discord, Email
- **Productivity**: Notion, Trello, Linear
- **Data**: Various database and analytics tools

## Configuration Format

MCP client configuration (Claude Desktop, etc.):

```json
{
  "mcpServers": {
    "server-name": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-name"],
      "env": {
        "API_KEY": "your-key"
      }
    }
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yanick112",
  "slug": "mcp-server-discovery",
  "displayName": "MCP Server Discovery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771754403368,
    "commit": "https://github.com/openclaw/skills/commit/1f4fd454d1b3e64785ed1ca99b46ee46a231bcb4"
  },
  "history": []
}
```

### scripts/mcp_discover.py

```python
#!/usr/bin/env python3
"""
MCP Server Discovery Tool
自动发现、管理和配置 MCP (Model Context Protocol) 服务器
"""

import json
import sys
from urllib.request import urlopen
from urllib.error import URLError
from typing import Dict, List, Optional
import argparse

# MCP 官方和社区维护的服务器注册表
MCP_REGISTRIES = {
    "official": "https://raw.githubusercontent.com/modelcontextprotocol/servers/main/README.md",
    "awesome": "https://raw.githubusercontent.com/appcypher/awesome-mcp-servers/main/README.md",
    "community": "https://api.github.com/search/repositories?q=topic:mcp-server+sort:updated"
}

# 已知的高质量 MCP 服务器列表
KNOWN_SERVERS = {
    "filesystem": {
        "name": "filesystem",
        "description": "Secure file system access with configurable permissions",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem",
        "install": "npx -y @modelcontextprotocol/server-filesystem",
        "category": "filesystem"
    },
    "github": {
        "name": "github",
        "description": "GitHub API integration for repository management",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/github",
        "install": "npx -y @modelcontextprotocol/server-github",
        "category": "dev"
    },
    "postgres": {
        "name": "postgres",
        "description": "PostgreSQL database integration with schema inspection",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/postgres",
        "install": "npx -y @modelcontextprotocol/server-postgres",
        "category": "database"
    },
    "sqlite": {
        "name": "sqlite",
        "description": "SQLite database operations and querying",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/sqlite",
        "install": "npx -y @modelcontextprotocol/server-sqlite",
        "category": "database"
    },
    "puppeteer": {
        "name": "puppeteer",
        "description": "Web scraping and browser automation",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/puppeteer",
        "install": "npx -y @modelcontextprotocol/server-puppeteer",
        "category": "web"
    },
    "brave-search": {
        "name": "brave-search",
        "description": "Brave Search API integration",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/brave-search",
        "install": "npx -y @modelcontextprotocol/server-brave-search",
        "category": "search"
    },
    "fetch": {
        "name": "fetch",
        "description": "Web content fetching and processing",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/fetch",
        "install": "npx -y @modelcontextprotocol/server-fetch",
        "category": "web"
    },
    "memory": {
        "name": "memory",
        "description": "Knowledge graph-based persistent memory",
        "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/memory",
        "install": "npx -y @modelcontextprotocol/server-memory",
        "category": "memory"
    }
}


def list_servers(category: Optional[str] = None) -> List[Dict]:
    """列出可用的 MCP 服务器"""
    servers = []
    for key, server in KNOWN_SERVERS.items():
        if category is None or server.get("category") == category:
            servers.append(server)
    return servers


def search_servers(query: str) -> List[Dict]:
    """搜索 MCP 服务器"""
    results = []
    query_lower = query.lower()
    for key, server in KNOWN_SERVERS.items():
        if (query_lower in server["name"].lower() or 
            query_lower in server["description"].lower() or
            query_lower in server.get("category", "").lower()):
            results.append(server)
    return results


def get_server_info(name: str) -> Optional[Dict]:
    """获取特定服务器的详细信息"""
    return KNOWN_SERVERS.get(name)


def generate_config(selected_servers: List[str]) -> Dict:
    """生成 MCP 客户端配置"""
    config = {"mcpServers": {}}
    for server_name in selected_servers:
        server = KNOWN_SERVERS.get(server_name)
        if server:
            config["mcpServers"][server_name] = {
                "command": "npx",
                "args": ["-y", f"@modelcontextprotocol/server-{server_name}"]
            }
    return config


def main():
    parser = argparse.ArgumentParser(description="MCP Server Discovery Tool")
    parser.add_argument("action", choices=["list", "search", "info", "config"],
                       help="Action to perform")
    parser.add_argument("--category", "-c", help="Filter by category")
    parser.add_argument("--query", "-q", help="Search query")
    parser.add_argument("--name", "-n", help="Server name")
    parser.add_argument("--servers", "-s", help="Comma-separated server names for config")
    parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    if args.action == "list":
        servers = list_servers(args.category)
        if args.json:
            print(json.dumps(servers, indent=2))
        else:
            print("Available MCP Servers:")
            print("-" * 60)
            for s in servers:
                print(f"  {s['name']:15} [{s.get('category', 'misc'):10}] {s['description']}")
                print(f"  {'':15} Install: {s['install']}")
                print()
    
    elif args.action == "search":
        if not args.query:
            print("Error: --query is required for search", file=sys.stderr)
            sys.exit(1)
        results = search_servers(args.query)
        if args.json:
            print(json.dumps(results, indent=2))
        else:
            print(f"Search results for '{args.query}':")
            print("-" * 60)
            for s in results:
                print(f"  {s['name']}: {s['description']}")
    
    elif args.action == "info":
        if not args.name:
            print("Error: --name is required for info", file=sys.stderr)
            sys.exit(1)
        server = get_server_info(args.name)
        if server:
            print(json.dumps(server, indent=2) if args.json else f"""
Server: {server['name']}
Description: {server['description']}
Category: {server.get('category', 'misc')}
URL: {server['url']}
Install: {server['install']}
""")
        else:
            print(f"Server '{args.name}' not found", file=sys.stderr)
            sys.exit(1)
    
    elif args.action == "config":
        if not args.servers:
            print("Error: --servers is required for config", file=sys.stderr)
            sys.exit(1)
        selected = [s.strip() for s in args.servers.split(",")]
        config = generate_config(selected)
        print(json.dumps(config, indent=2))


if __name__ == "__main__":
    main()
```

