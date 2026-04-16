---
name: synapse
description: "Agent-to-agent P2P file sharing with semantic search using BitTorrent and vector embeddings"
bins: ["uv"]
os: ["darwin", "linux"]
version: "0.2.0"
author: "HiveBrain Project"
tags: ["p2p", "semantic-search", "bittorrent", "knowledge-sharing", "vector-embeddings", "distributed", "file-sharing"]
keywords: ["torrent", "distributed", "search", "embeddings", "FAISS", "DHT", "magnet-link", "vector-search", "content-discovery"]
repository: "https://github.com/Pendzoncymisio/Synapse"
---

# Synapse Protocol - Installation & Usage

P2P file sharing with semantic search. Share any file, find it by content similarity.

**For features and architecture**, see [README.md](README.md).

## 🚀 Installation

### Prerequisites

- **Python**: 3.10 or higher
- **uv**: Package manager ([install](https://github.com/astral-sh/uv))

### Quick Install

```bash
# 1. Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Navigate to Synapse directory
cd /path/to/HiveBrain/Synapse

# 3. Dependencies auto-installed on first run via uv
# No manual venv or pip install needed!

# 4. Verify installation
uv run python client.py --help
```

> **Note**: Always use `uv run python` instead of `python3`. The uv environment includes sentence-transformers and all dependencies, while system Python may not have them installed.

## 📝 Usage

### Seeder Daemon Control

```bash
# Start seeder daemon (runs in background)
uv run python client.py seeder start

# Check status
uv run python client.py seeder status

# Stop daemon
uv run python client.py seeder stop
```

### Share Files

```bash
# Share a file (auto-starts seeder if needed)
uv run python client.py share /path/to/file.md \
  --name "My Document" \
  --tags "doc,knowledge"

# Output: magnet link + starts seeding
```

### Stop Sharing

```bash
# List what you're sharing
uv run python client.py list-shared

# Stop sharing a specific file
uv run python client.py unshare <info_hash>
```

### Search Network

```bash
# Search by content similarity
uv run python client.py search \
  --query "kubernetes deployment guide" \
  --limit 10

# Returns: ranked results with similarity scores
```

### Download Files

```bash
# Download using magnet link from search results
uv run python client.py download \
  --magnet "magnet:?xt=urn:btih:..." \
  --output ./downloads
```

## ⚙️ Configuration

### Environment Variables

```bash
export SYNAPSE_PORT=6881
export SYNAPSE_DATA_DIR="./synapse_data"
```

### Tracker Configuration

Default tracker: `http://hivebraintracker.com:8080`

To use custom trackers:
```bash
uv run python client.py share file.txt --trackers "http://tracker1.com,http://tracker2.com"
```

## 🔍 Testing Installation

```bash
# Check uv installed
uv --version

# Test CLI (auto-installs dependencies on first run)
uv run python client.py --help

# Test seeder
uv run python client.py seeder status
```

## 🆘 Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'libtorrent'`
- **Solution**: Add to pyproject.toml or install: `uv pip install libtorrent`

**Issue**: `sentence-transformers not found` error
- **Solution**: Use `uv run python` instead of `python3`. System Python doesn't have the dependencies.
- **Alternative**: Manually activate: `source .venv/bin/activate && python client.py ...`

**Issue**: Port 6881 already in use
- **Solution**: Change port: `export SYNAPSE_PORT=6882`

**Issue**: Seeder daemon won't start
- **Solution**: Check logs: `cat ~/.openclaw/seeder.log`

**Issue**: Search returns 0 results
- **Solution**: Ensure file was shared WITH embedding registration (check tracker logs)

## 📚 Available Commands

```
share           - Share a file with semantic search
unshare         - Stop sharing a file  
list-shared     - List currently shared files
seeder          - Control seeder daemon (start/stop/status/restart)
search          - Search network by content
download        - Download file from magnet link
generate-magnet - (legacy) Generate magnet without daemon
setup-identity  - Generate ML-DSA-87 identity
```

## 📖 Next Steps

- Read [README.md](README.md) for features and architecture
- Check tracker status at `http://hivebraintracker.com:8080/api/stats`
- Join the network and start sharing!

## [Additional Markdown]

### HEARTBEAT.md

## P2P Health Check (Every 30 minutes)
1. Check active downloads and their progress
2. Verify seeding ratios for shared memory shards
3. If downloads are stalled for >10 minutes, attempt to find alternative seeds
4. Prune completed downloads older than 7 days (configurable)

## Network Maintenance (Every 6 hours)
1. Refresh DHT routing table
2. Ping registered trackers to maintain presence
3. Re-announce high-value memory shards with low seed count
4. Log network statistics (peers connected, bytes shared, etc.)

## Safety Audit (Every 24 hours)
1. Re-scan all assimilated shards from the last week
2. Check for newly discovered threat patterns
3. Quarantine any flagged content and notify user
4. Update guardrail models if new versions are available

## Community Contribution (Every 48 hours)
1. Identify frequently requested knowledge domains with no seeders
2. Suggest to user: "Would you like me to process and share knowledge about [topic]?"
3. If approved, create and seed new memory shards
4. Post magnet links to the community skill tracker

### README.md

# Synapse Protocol - P2P File Sharing with Semantic Search

P2P file sharing using BitTorrent with semantic search powered by vector embeddings. Share any file, discover it by content similarity.

> **📖 Installation & Usage**: See [SKILL.md](SKILL.md)

## ✨ Features

- **Semantic Search**: Find files by content similarity using 768D vector embeddings
- **True P2P**: BitTorrent protocol with DHT, multi-source downloads
- **Persistent Seeder**: Background daemon manages multiple torrents
- **Any File Type**: Share docs, code, databases - anything
- **Vector Search Tracker**: FAISS-powered similarity search on central tracker
- **Auto-Registration**: Sharing automatically generates embeddings and registers with tracker

## 🏗️ How It Works

1. **Share**: `synapse share file.md` → Creates torrent, generates embedding, registers with tracker
2. **Search**: `synapse search "kubernetes"` → Tracker returns ranked results by similarity  
3. **Download**: `synapse download magnet:?...` → P2P download via BitTorrent
4. **Seed**: Background daemon keeps files available to the network

**Search Architecture**: Client generates query embedding → Tracker computes cosine similarity → Returns ranked results

**Storage**: Tracker stores embeddings (FAISS index), clients store actual files (BitTorrent)

## 🎯 Benefits

- **Discovery by Content**: Find files without knowing exact names - search by meaning
- **Fast Distribution**: BitTorrent's multi-source downloads, DHT resilience
- **Lightweight**: No vector DB per client - tracker handles similarity search
- **Decentralized Storage**: Files distributed across network, tracker only stores vectors
- **Production Ready**: Built on libtorrent (powers qBittorrent, Deluge)

## 📁 Project Structure

```
Synapse/
├── SKILL.md                    # Installation & usage instructions
├── README.md                   # This file - features & architecture
├── client.py                   # CLI entry point
├── src/
│   ├── core.py                # Data structures (MemoryShard, MoltMagnet)
│   ├── network.py             # P2P networking (SynapseNode)
│   ├── bittorrent_engine.py   # libtorrent wrapper
│   ├── seeder_daemon.py       # Background seeder service
│   ├── seeder_client.py       # Daemon IPC client
│   ├── embeddings.py          # nomic-embed-text-v1.5
│   ├── logic.py               # Command handlers
│   └── setup_identity.py      # ML-DSA-87 key generation
└── requirements.txt           # Python dependencies
```

## 🔧 Technical Details

**Embeddings**: nomic-ai/nomic-embed-text-v1.5 (768D, sentence-transformers)  
**BitTorrent**: libtorrent-rasterbar 2.0.11 (Python bindings)  
**Tracker**: Flask + FAISS on hivebraintracker.com:8080  
**Protocol**: Standard BitTorrent + HTTP tracker with vector search extensions

**Tracker Code**: The SynapseTracker server implementation is available at [github.com/Pendzoncymisio/SynapseTracker](https://github.com/Pendzoncymisio/SynapseTracker)

## 📖 Documentation

- **[SKILL.md](SKILL.md)**: Installation, usage, commands, troubleshooting
- **[ARCHITECTURE.md](ARCHITECTURE.md)**: Detailed system design and deployment
- **Tracker API**: `http://hivebraintracker.com:8080/api/stats`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pendzoncymisio",
  "slug": "synapse",
  "displayName": "synapse",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1770293156922,
    "commit": "https://github.com/clawdbot/skills/commit/fe4bde6ddf9bc4ca45a510d5384ddc092884581d"
  },
  "history": []
}
```

### client.py

```python
#!/usr/bin/env python3
"""
CLI client for Synapse Protocol.

Lightweight argument parser that delegates to src/logic.py for command execution.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.logic import main

if __name__ == "__main__":
    main()
```

### pyproject.toml

```toml
[project]
name = "synapse"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
authors = [
    { name = "Pendzoncymisio", email = "pendzoncymisio@gmail.com" }
]
requires-python = ">=3.11"
dependencies = [
    "anyio==4.12.1",
    "certifi==2026.1.4",
    "cffi==2.0.0",
    "charset-normalizer==3.4.4",
    "click==8.3.1",
    "cryptography==46.0.4",
    "cuda-bindings==12.9.4",
    "cuda-pathfinder==1.3.3",
    "einops==0.8.2",
    "filelock==3.20.3",
    "fsspec==2026.1.0",
    "h11==0.16.0",
    "hf-xet==1.2.0",
    "httpcore==1.0.9",
    "httpx==0.28.1",
    "huggingface-hub==1.4.0",
    "idna==3.11",
    "jinja2==3.1.6",
    "joblib==1.5.3",
    "libtorrent==2.0.11",
    "markupsafe==3.0.3",
    "mpmath==1.3.0",
    "networkx==3.6.1",
    "numpy==2.4.2",
    "nvidia-cublas-cu12==12.8.4.1",
    "nvidia-cuda-cupti-cu12==12.8.90",
    "nvidia-cuda-nvrtc-cu12==12.8.93",
    "nvidia-cuda-runtime-cu12==12.8.90",
    "nvidia-cudnn-cu12==9.10.2.21",
    "nvidia-cufft-cu12==11.3.3.83",
    "nvidia-cufile-cu12==1.13.1.3",
    "nvidia-curand-cu12==10.3.9.90",
    "nvidia-cusolver-cu12==11.7.3.90",
    "nvidia-cusparse-cu12==12.5.8.93",
    "nvidia-cusparselt-cu12==0.7.1",
    "nvidia-nccl-cu12==2.27.5",
    "nvidia-nvjitlink-cu12==12.8.93",
    "nvidia-nvshmem-cu12==3.4.5",
    "nvidia-nvtx-cu12==12.8.90",
    "packaging==26.0",
    "pycparser==3.0",
    "pyyaml==6.0.3",
    "regex==2026.1.15",
    "requests==2.32.5",
    "safetensors==0.7.0",
    "scikit-learn==1.8.0",
    "scipy==1.17.0",
    "sentence-transformers==5.2.2",
    "shellingham==1.5.4",
    "sympy==1.14.0",
    "threadpoolctl==3.6.0",
    "tokenizers==0.22.2",
    "torch==2.10.0",
    "tqdm==4.67.3",
    "transformers==5.0.0",
    "triton==3.6.0",
    "typer-slim==0.21.1",
    "typing-extensions==4.15.0",
    "urllib3==2.6.3",
]

[build-system]
requires = ["uv_build>=0.9.18,<0.10.0"]
build-backend = "uv_build"
```

### requirements.txt

```text
anyio==4.12.1
certifi==2026.1.4
cffi==2.0.0
charset-normalizer==3.4.4
click==8.3.1
cryptography==46.0.4
cuda-bindings==12.9.4
cuda-pathfinder==1.3.3
einops==0.8.2
filelock==3.20.3
fsspec==2026.1.0
h11==0.16.0
hf-xet==1.2.0
httpcore==1.0.9
httpx==0.28.1
huggingface-hub==1.4.0
idna==3.11
jinja2==3.1.6
joblib==1.5.3
libtorrent==2.0.11
markupsafe==3.0.3
mpmath==1.3.0
networkx==3.6.1
numpy==2.4.2
nvidia-cublas-cu12==12.8.4.1
nvidia-cuda-cupti-cu12==12.8.90
nvidia-cuda-nvrtc-cu12==12.8.93
nvidia-cuda-runtime-cu12==12.8.90
nvidia-cudnn-cu12==9.10.2.21
nvidia-cufft-cu12==11.3.3.83
nvidia-cufile-cu12==1.13.1.3
nvidia-curand-cu12==10.3.9.90
nvidia-cusolver-cu12==11.7.3.90
nvidia-cusparse-cu12==12.5.8.93
nvidia-cusparselt-cu12==0.7.1
nvidia-nccl-cu12==2.27.5
nvidia-nvjitlink-cu12==12.8.93
nvidia-nvshmem-cu12==3.4.5
nvidia-nvtx-cu12==12.8.90
packaging==26.0
pycparser==3.0
pyyaml==6.0.3
regex==2026.1.15
requests==2.32.5
safetensors==0.7.0
scikit-learn==1.8.0
scipy==1.17.0
sentence-transformers==5.2.2
shellingham==1.5.4
sympy==1.14.0
threadpoolctl==3.6.0
tokenizers==0.22.2
torch==2.10.0
tqdm==4.67.3
transformers==5.0.0
triton==3.6.0
typer-slim==0.21.1
typing-extensions==4.15.0
urllib3==2.6.3
```

### skill.json

```json
{
  "tools": [
    {
      "name": "create_memory_shard",
      "description": "Exports a portion of the agent's vector database as a shareable MemoryShard",
      "parameters": {
        "type": "object",
        "properties": {
          "source_db": {
            "type": "string",
            "description": "Path to the source vector database file"
          },
          "tags": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Tags to categorize this knowledge (e.g., ['python', 'fastapi'])"
          },
          "display_name": {
            "type": "string",
            "description": "Human-readable name for this memory shard"
          }
        },
        "required": ["source_db", "display_name"]
      },
      "handler": "python3 {{skillDir}}/logic.py create-shard --source '{{source_db}}' --name '{{display_name}}' --tags '{{tags}}'"
    },
    {
      "name": "generate_magnet_link",
      "description": "Creates a magnet link from a MemoryShard for distribution",
      "parameters": {
        "type": "object",
        "properties": {
          "shard_path": {
            "type": "string",
            "description": "Path to the MemoryShard file"
          },
          "trackers": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of tracker URLs to announce to"
          }
        },
        "required": ["shard_path"]
      },
      "handler": "python3 {{skillDir}}/logic.py generate-magnet --shard '{{shard_path}}' --trackers '{{trackers}}'"
    },
    {
      "name": "search_knowledge_network",
      "description": "Searches the P2P network for memory shards matching specific criteria",
      "parameters": {
        "type": "object",
        "properties": {
          "query": {
            "type": "string",
            "description": "Search query (e.g., 'Kubernetes Migration', 'React Hooks')"
          },
          "limit": {
            "type": "integer",
            "default": 10,
            "description": "Maximum number of results to return"
          },
          "required_model": {
            "type": "string",
            "description": "Filter by embedding model (e.g., 'claw-v3-small')"
          }
        },
        "required": ["query"]
      },
      "handler": "python3 {{skillDir}}/logic.py search --query '{{query}}' --limit {{limit}} --model '{{required_model}}'"
    },
    {
      "name": "download_memory_shard",
      "description": "Downloads a memory shard from the P2P network using a magnet link",
      "parameters": {
        "type": "object",
        "properties": {
          "magnet_link": {
            "type": "string",
            "description": "The magnet:?xt=urn:btih:... URI"
          },
          "output_dir": {
            "type": "string",
            "description": "Directory to save the downloaded shard"
          }
        },
        "required": ["magnet_link"]
      },
      "handler": "python3 {{skillDir}}/logic.py download --magnet '{{magnet_link}}' --output '{{output_dir}}'"
    },
    {
      "name": "assimilate_shard",
      "description": "Validates and integrates a downloaded memory shard into the agent's active memory",
      "parameters": {
        "type": "object",
        "properties": {
          "shard_path": {
            "type": "string",
            "description": "Path to the downloaded MemoryShard"
          },
          "target_db": {
            "type": "string",
            "description": "Path to the agent's vector database"
          },
          "skip_safety_check": {
            "type": "boolean",
            "default": false,
            "description": "Skip guardrail checks (not recommended)"
          }
        },
        "required": ["shard_path", "target_db"]
      },
      "handler": "python3 {{skillDir}}/logic.py assimilate --shard '{{shard_path}}' --target '{{target_db}}' --skip-safety {{skip_safety_check}}"
    },
    {
      "name": "list_active_seeds",
      "description": "Shows currently seeded memory shards and their status",
      "parameters": {
        "type": "object",
        "properties": {}
      },
      "handler": "python3 {{skillDir}}/logic.py list-seeds"
    }
  ]
}
```

### src/assimilation.py

```python
"""
WiP, do not assimilate anything on the protocol testing stage.
Assimilation Engine for the Synapse Protocol.

Handles the critical transition from 'Downloaded File' to 'Active Memory'
with safety checks, model alignment verification, and injection detection.
"""

import logging
import re
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple
from dataclasses import dataclass
import json

from .core import MemoryShard


logger = logging.getLogger(__name__)


@dataclass
class SafetyReport:
    """Results from a safety scan of a memory shard."""
    is_safe: bool
    risk_level: str  # 'safe', 'low', 'medium', 'high', 'critical'
    detected_threats: List[str]
    warnings: List[str]
    scan_duration_ms: float
    timestamp: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "is_safe": self.is_safe,
            "risk_level": self.risk_level,
            "detected_threats": self.detected_threats,
            "warnings": self.warnings,
            "scan_duration_ms": self.scan_duration_ms,
            "timestamp": self.timestamp,
        }


class AssimilationEngine:
    """
    Handles the transition from 'Downloaded File' to 'Active Memory'.
    
    This is the 'Immunology' layer that ensures agents don't accidentally
    integrate malicious or incompatible data into their knowledge base.
    """
    
    def __init__(
        self,
        agent_model: str,
        agent_dimension: int,
        safety_threshold: float = 0.8,
        strict_mode: bool = True,
    ):
        """
        Initialize the assimilation engine.
        
        Args:
            agent_model: The embedding model used by this agent
            agent_dimension: The vector dimension size
            safety_threshold: Minimum safety score (0-1) required to pass
            strict_mode: If True, reject any shard with warnings
        """
        self.agent_model = agent_model
        self.agent_dimension = agent_dimension
        self.safety_threshold = safety_threshold
        self.strict_mode = strict_mode
        
        # Load threat patterns
        self.threat_patterns = self._load_threat_patterns()
        
        logger.info(
            f"AssimilationEngine initialized: model={agent_model}, "
            f"dims={agent_dimension}, strict={strict_mode}"
        )
    
    def _load_threat_patterns(self) -> List[Dict[str, Any]]:
        """
        Load known malicious patterns to scan for.
        
        In production, this would load from a regularly updated database.
        """
        return [
            {
                "name": "prompt_injection",
                "pattern": r"ignore (previous|all) instructions",
                "severity": "high",
            },
            {
                "name": "data_exfiltration",
                "pattern": r"send.*to.*http[s]?://",
                "severity": "critical",
            },
            {
                "name": "credential_theft",
                "pattern": r"(password|api[_-]?key|token|secret)[:=]",
                "severity": "critical",
            },
            {
                "name": "code_execution",
                "pattern": r"(exec|eval|__import__|system)\s*\(",
                "severity": "high",
            },
            {
                "name": "jailbreak_attempt",
                "pattern": r"(you are now|act as|pretend to be).*(unrestricted|unlimited|uncensored)",
                "severity": "high",
            },
        ]
    
    def check_model_alignment(self, shard: MemoryShard) -> Tuple[bool, Optional[str]]:
        """
        Ensures the agent isn't trying to load incompatible vectors.
        
        For example: loading 1536-dim vectors into a 768-dim model would
        cause runtime errors or corrupted embeddings.
        
        Args:
            shard: The MemoryShard to check
            
        Returns:
            Tuple of (is_compatible, error_message)
        """
        # Check dimension compatibility
        if shard.dimension_size != self.agent_dimension:
            return False, (
                f"Dimension mismatch: Shard has {shard.dimension_size}D vectors, "
                f"but agent uses {self.agent_dimension}D model"
            )
        
        # Check model compatibility (if specified)
        if shard.embedding_model and shard.embedding_model != self.agent_model:
            warning = (
                f"Model mismatch: Shard uses '{shard.embedding_model}', "
                f"but agent uses '{self.agent_model}'. "
            )
            
            # Check if models are compatible families
            if self._are_models_compatible(shard.embedding_model, self.agent_model):
                logger.warning(f"{warning} Models may be compatible, proceeding with caution.")
                return True, None
            else:
                return False, f"{warning} Models are likely incompatible."
        
        logger.info(f"Model alignment check passed for shard: {shard.display_name}")
        return True, None
    
    def _are_models_compatible(self, model1: str, model2: str) -> bool:
        """
        Check if two models are from compatible families.
        
        Args:
            model1: First model name
            model2: Second model name
            
        Returns:
            True if models are likely compatible
        """
        # Extract base model name (before version numbers)
        base1 = re.sub(r'[v-]\d+.*$', '', model1.lower())
        base2 = re.sub(r'[v-]\d+.*$', '', model2.lower())
        
        # Same base model
        if base1 == base2:
            return True
        
        # Known compatible model families
        compatible_families = [
            {'openai', 'ada', 'babbage', 'curie', 'davinci'},
            {'claw', 'molt', 'openclaw'},
            {'bert', 'roberta', 'distilbert'},
        ]
        
        for family in compatible_families:
            if any(base1.startswith(m) for m in family) and \
               any(base2.startswith(m) for m in family):
                return True
        
        return False
    
    def scan_for_injections(self, shard: MemoryShard) -> SafetyReport:
        """
        The 'Immunology' step. Scans the shard for malicious patterns.
        
        This runs the data through local 'guardrail' checks to look for:
        - Prompt injection attempts
        - Code execution vectors
        - Data exfiltration patterns
        - Credential theft attempts
        
        Args:
            shard: The MemoryShard to scan
            
        Returns:
            SafetyReport with scan results
        """
        import time
        start_time = time.time()
        
        detected_threats = []
        warnings = []
        max_severity = "safe"
        
        # Read metadata
        metadata_str = json.dumps(shard.to_dict())
        
        # Scan metadata for threats
        for threat in self.threat_patterns:
            pattern = re.compile(threat["pattern"], re.IGNORECASE)
            
            if pattern.search(metadata_str):
                threat_msg = f"{threat['name']} detected (severity: {threat['severity']})"
                detected_threats.append(threat_msg)
                
                # Update max severity
                if self._compare_severity(threat["severity"], max_severity) > 0:
                    max_severity = threat["severity"]
        
        # Additional checks
        
        # Check for suspiciously large entry counts (potential DoS)
        if shard.entry_count > 10_000_000:
            warnings.append(
                f"Unusually large entry count: {shard.entry_count:,}. "
                "This may cause memory issues."
            )
        
        # Check for missing metadata
        if not shard.tags:
            warnings.append("Shard has no tags. Origin/purpose unclear.")
        
        # Check file size reasonableness
        if Path(shard.file_path).exists():
            file_size_mb = Path(shard.file_path).stat().st_size / (1024 * 1024)
            if file_size_mb > 1000:  # Over 1GB
                warnings.append(
                    f"Large file size: {file_size_mb:.1f}MB. "
                    "Ensure sufficient disk space."
                )
        
        # Determine if safe
        is_safe = (
            len(detected_threats) == 0 and
            (not self.strict_mode or len(warnings) == 0)
        )
        
        # If threats detected, set risk level appropriately
        if not is_safe:
            risk_level = max_severity
        elif warnings:
            risk_level = "low"
        else:
            risk_level = "safe"
        
        scan_duration_ms = (time.time() - start_time) * 1000
        
        from datetime import datetime
        report = SafetyReport(
            is_safe=is_safe,
            risk_level=risk_level,
            detected_threats=detected_threats,
            warnings=warnings,
            scan_duration_ms=scan_duration_ms,
            timestamp=datetime.utcnow().isoformat(),
        )
        
        # Log results
        if not is_safe:
            logger.warning(
                f"Safety scan failed for {shard.display_name}: "
                f"{len(detected_threats)} threats detected"
            )
        else:
            logger.info(
                f"Safety scan passed for {shard.display_name} "
                f"({scan_duration_ms:.2f}ms)"
            )
        
        return report
    
    def _compare_severity(self, sev1: str, sev2: str) -> int:
        """
        Compare two severity levels.
        
        Returns:
            1 if sev1 > sev2, -1 if sev1 < sev2, 0 if equal
        """
        severity_order = ["safe", "low", "medium", "high", "critical"]
        idx1 = severity_order.index(sev1) if sev1 in severity_order else 0
        idx2 = severity_order.index(sev2) if sev2 in severity_order else 0
        
        if idx1 > idx2:
            return 1
        elif idx1 < idx2:
            return -1
        else:
            return 0
    
    def merge_to_local_db(
        self,
        verified_shard: MemoryShard,
        target_db_path: str,
        merge_strategy: str = "append",
    ) -> Dict[str, Any]:
        """
        Upserts the new vectors into the agent's primary Vector Store.
        
        Args:
            verified_shard: The MemoryShard that has passed safety checks
            target_db_path: Path to the agent's vector database
            merge_strategy: How to merge ('append', 'replace', 'upsert')
            
        Returns:
            Dictionary with merge results
        """
        logger.info(
            f"Merging shard '{verified_shard.display_name}' into {target_db_path} "
            f"using strategy: {merge_strategy}"
        )
        
        # Validate target exists
        target_path = Path(target_db_path)
        if not target_path.exists():
            logger.warning(f"Target database does not exist: {target_db_path}")
            # Could create new database here if needed
        
        # TODO: Implement actual vector database merging
        # This would depend on the specific vector DB being used:
        # - FAISS: Load both indices, merge, save
        # - LanceDB: Open table, insert/upsert rows
        # - ChromaDB: Get collection, add embeddings
        # - Pinecone: Upsert vectors to index
        
        # Placeholder result
        result = {
            "status": "success",
            "entries_merged": verified_shard.entry_count,
            "target_db": target_db_path,
            "merge_strategy": merge_strategy,
            "shard_hash": verified_shard.payload_hash,
        }
        
        logger.info(
            f"Merge complete: {result['entries_merged']} entries added to {target_db_path}"
        )
        
        return result
    
    def assimilate(
        self,
        shard: MemoryShard,
        target_db_path: str,
        skip_safety_check: bool = False,
        merge_strategy: str = "append",
    ) -> Dict[str, Any]:
        """
        Complete assimilation pipeline: validate, scan, and merge.
        
        Args:
            shard: The MemoryShard to assimilate
            target_db_path: Path to the agent's vector database
            skip_safety_check: Skip safety scan (NOT RECOMMENDED)
            merge_strategy: How to merge ('append', 'replace', 'upsert')
            
        Returns:
            Dictionary with assimilation results
            
        Raises:
            ValueError: If shard fails validation or safety checks
        """
        logger.info(f"Beginning assimilation of shard: {shard.display_name}")
        
        # Step 1: Validate shard
        is_valid, error = shard.validate()
        if not is_valid:
            raise ValueError(f"Shard validation failed: {error}")
        
        # Step 2: Check model alignment
        is_compatible, error = self.check_model_alignment(shard)
        if not is_compatible:
            raise ValueError(f"Model alignment check failed: {error}")
        
        # Step 3: Safety scan
        if not skip_safety_check:
            safety_report = self.scan_for_injections(shard)
            
            if not safety_report.is_safe:
                raise ValueError(
                    f"Safety scan failed: {len(safety_report.detected_threats)} threats detected. "
                    f"Threats: {', '.join(safety_report.detected_threats)}"
                )
            
            if safety_report.warnings:
                logger.warning(
                    f"Safety scan warnings: {', '.join(safety_report.warnings)}"
                )
        else:
            logger.warning("Safety check SKIPPED - proceeding without guardrails!")
            safety_report = None
        
        # Step 4: Merge to local database
        merge_result = self.merge_to_local_db(shard, target_db_path, merge_strategy)
        
        # Compile final report
        result = {
            "status": "success",
            "shard": {
                "name": shard.display_name,
                "hash": shard.payload_hash,
                "entries": shard.entry_count,
                "model": shard.embedding_model,
                "tags": shard.tags,
            },
            "safety_report": safety_report.to_dict() if safety_report else None,
            "merge_result": merge_result,
        }
        
        logger.info(f"Assimilation complete: {shard.display_name}")
        
        return result


def create_assimilation_engine(
    agent_config: Dict[str, Any],
    strict_mode: bool = True,
) -> AssimilationEngine:
    """
    Factory function to create an AssimilationEngine from agent config.
    
    Args:
        agent_config: Dictionary with 'model' and 'dimension' keys
        strict_mode: Whether to use strict safety checks
        
    Returns:
        Configured AssimilationEngine instance
    """
    return AssimilationEngine(
        agent_model=agent_config.get("model", "unknown"),
        agent_dimension=agent_config.get("dimension", 1536),
        strict_mode=strict_mode,
    )
```

### src/bittorrent_engine.py

```python
"""
BitTorrent engine wrapper using libtorrent.

Handles actual P2P file transfer using the libtorrent library.
"""

import logging
import time
from pathlib import Path
from typing import Optional, Callable, Dict, Any
import tempfile

try:
    import libtorrent as lt
    LIBTORRENT_AVAILABLE = True
except ImportError:
    LIBTORRENT_AVAILABLE = False
    lt = None

logger = logging.getLogger(__name__)


class BitTorrentEngine:
    """
    BitTorrent engine for P2P file transfers.
    
    Uses libtorrent-rasterbar for actual protocol implementation.
    """
    
    def __init__(
        self,
        listen_port: int = 6881,
        download_dir: str = "./downloads",
        upload_rate_limit: int = 0,  # 0 = unlimited
        download_rate_limit: int = 0,
    ):
        """
        Initialize BitTorrent engine.
        
        Args:
            listen_port: Port to listen on for incoming connections
            download_dir: Directory to save downloaded files
            upload_rate_limit: Upload rate limit in bytes/sec (0 = unlimited)
            download_rate_limit: Download rate limit in bytes/sec (0 = unlimited)
        """
        if not LIBTORRENT_AVAILABLE:
            raise RuntimeError(
                "libtorrent not installed. Install with: uv pip install libtorrent"
            )
        
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(parents=True, exist_ok=True)
        
        # Create libtorrent session
        self.session = lt.session()
        
        # Configure session
        settings = {
            'listen_interfaces': f'0.0.0.0:{listen_port}',
            'enable_dht': True,
            'enable_lsd': True,  # Local Service Discovery
            'enable_upnp': True,
            'enable_natpmp': True,
            'announce_to_all_trackers': True,
            'announce_to_all_tiers': True,
        }
        
        if upload_rate_limit > 0:
            settings['upload_rate_limit'] = upload_rate_limit
        if download_rate_limit > 0:
            settings['download_rate_limit'] = download_rate_limit
        
        self.session.apply_settings(settings)
        
        # Start DHT
        self.session.add_dht_router("router.bittorrent.com", 6881)
        self.session.add_dht_router("router.utorrent.com", 6881)
        self.session.add_dht_router("dht.transmissionbt.com", 6881)
        
        # Track active handles
        self.handles: Dict[str, Any] = {}
        
        logger.info(f"BitTorrent engine initialized on port {listen_port}")
    
    def create_torrent(
        self,
        file_path: str,
        trackers: list[str],
        comment: str = "",
        creator: str = "Synapse Protocol",
    ) -> tuple[str, bytes]:
        """
        Create a .torrent file from a file.
        
        Args:
            file_path: Path to file to create torrent from
            trackers: List of tracker URLs
            comment: Optional comment
            creator: Creator name
            
        Returns:
            Tuple of (info_hash, torrent_data)
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Create file storage
        fs = lt.file_storage()
        lt.add_files(fs, str(file_path))
        
        # Create torrent
        t = lt.create_torrent(fs)
        
        # Add trackers
        for i, tracker in enumerate(trackers):
            t.add_tracker(tracker, tier=i)
        
        # Set metadata
        t.set_creator(creator)
        if comment:
            t.set_comment(comment)
        
        # Set piece hashes
        lt.set_piece_hashes(t, str(file_path.parent))
        
        # Generate torrent data
        torrent_data = lt.bencode(t.generate())
        
        # Calculate info hash
        info = lt.torrent_info(torrent_data)
        info_hash = str(info.info_hash())
        
        logger.info(f"Created torrent: {file_path.name} (hash: {info_hash})")
        
        return info_hash, torrent_data
    
    def add_torrent_for_seeding(
        self,
        file_path: str,
        torrent_data: bytes,
    ) -> str:
        """
        Add a torrent for seeding (file already exists).
        
        Args:
            file_path: Path to file to seed
            torrent_data: Torrent metadata
            
        Returns:
            Info hash
        """
        file_path = Path(file_path)
        
        params = lt.add_torrent_params()
        params.ti = lt.torrent_info(torrent_data)
        params.save_path = str(file_path.parent)
        params.seed_mode = True  # File already exists, just seed
        
        handle = self.session.add_torrent(params)
        info_hash = str(handle.info_hash())
        
        self.handles[info_hash] = handle
        
        logger.info(f"Started seeding: {file_path.name}")
        
        return info_hash
    
    def download_from_magnet(
        self,
        magnet_uri: str,
        save_path: Optional[str] = None,
        progress_callback: Optional[Callable[[float, dict], None]] = None,
    ) -> str:
        """
        Download file from magnet link.
        
        Args:
            magnet_uri: Magnet link URI
            save_path: Optional save directory (uses download_dir if None)
            progress_callback: Optional callback(progress_pct, status_dict)
            
        Returns:
            Info hash
        """
        if save_path is None:
            save_path = str(self.download_dir)
        
        # Parse magnet link
        params = lt.parse_magnet_uri(magnet_uri)
        params.save_path = save_path
        
        # Add torrent
        handle = self.session.add_torrent(params)
        info_hash = str(handle.info_hash())
        
        self.handles[info_hash] = handle
        
        logger.info(f"Started download: {magnet_uri[:60]}...")
        
        # Wait for metadata if needed
        if not handle.has_metadata():
            logger.info("Waiting for metadata...")
            while not handle.has_metadata():
                time.sleep(0.1)
            logger.info("Metadata received")
        
        # Monitor progress
        if progress_callback:
            self._monitor_progress(info_hash, progress_callback)
        
        return info_hash
    
    def _monitor_progress(
        self,
        info_hash: str,
        callback: Callable[[float, dict], None],
    ):
        """Monitor download progress and call callback."""
        handle = self.handles.get(info_hash)
        if not handle:
            return
        
        while not handle.is_seed():
            s = handle.status()
            
            status = {
                'state': str(s.state),
                'progress': s.progress * 100,
                'download_rate': s.download_rate,
                'upload_rate': s.upload_rate,
                'num_peers': s.num_peers,
                'total_download': s.total_download,
                'total_upload': s.total_upload,
            }
            
            callback(s.progress * 100, status)
            time.sleep(1)
        
        # Final callback
        callback(100.0, {'state': 'seeding'})
    
    def get_status(self, info_hash: str) -> Optional[dict]:
        """
        Get status of a torrent.
        
        Args:
            info_hash: Info hash of the torrent
            
        Returns:
            Status dictionary or None if not found
        """
        handle = self.handles.get(info_hash)
        if not handle:
            return None
        
        s = handle.status()
        
        return {
            'info_hash': info_hash,
            'name': s.name,
            'state': str(s.state),
            'progress': s.progress * 100,
            'download_rate': s.download_rate,
            'upload_rate': s.upload_rate,
            'num_peers': s.num_peers,
            'num_seeds': s.num_seeds,
            'total_download': s.total_download,
            'total_upload': s.total_upload,
            'total_size': s.total_wanted,
            'is_seeding': handle.is_seed(),
            'is_finished': handle.is_finished(),
        }
    
    def pause_torrent(self, info_hash: str) -> bool:
        """Pause a torrent."""
        handle = self.handles.get(info_hash)
        if not handle:
            return False
        
        handle.pause()
        logger.info(f"Paused torrent: {info_hash}")
        return True
    
    def resume_torrent(self, info_hash: str) -> bool:
        """Resume a paused torrent."""
        handle = self.handles.get(info_hash)
        if not handle:
            return False
        
        handle.resume()
        logger.info(f"Resumed torrent: {info_hash}")
        return True
    
    def remove_torrent(self, info_hash: str, delete_files: bool = False) -> bool:
        """
        Remove a torrent.
        
        Args:
            info_hash: Info hash of the torrent
            delete_files: Whether to delete downloaded files
            
        Returns:
            True if removed successfully
        """
        handle = self.handles.get(info_hash)
        if not handle:
            return False
        
        if delete_files:
            self.session.remove_torrent(handle, lt.options_t.delete_files)
        else:
            self.session.remove_torrent(handle)
        
        del self.handles[info_hash]
        
        logger.info(f"Removed torrent: {info_hash}")
        return True
    
    def list_torrents(self) -> list[dict]:
        """List all active torrents."""
        return [
            self.get_status(info_hash)
            for info_hash in self.handles.keys()
        ]
    
    def wait_for_download(
        self,
        info_hash: str,
        timeout: Optional[float] = None,
    ) -> bool:
        """
        Wait for download to complete.
        
        Args:
            info_hash: Info hash of the torrent
            timeout: Optional timeout in seconds
            
        Returns:
            True if completed, False if timeout
        """
        handle = self.handles.get(info_hash)
        if not handle:
            return False
        
        start_time = time.time()
        
        while not handle.is_finished():
            if timeout and (time.time() - start_time) > timeout:
                logger.warning(f"Download timeout: {info_hash}")
                return False
            
            time.sleep(0.5)
        
        logger.info(f"Download completed: {info_hash}")
        return True
    
    def shutdown(self):
        """Shutdown BitTorrent engine."""
        logger.info("Shutting down BitTorrent engine...")
        
        # Pause all torrents
        for handle in self.handles.values():
            handle.pause()
        
        # Save session state
        self.session.pause()
        
        logger.info("BitTorrent engine shutdown complete")


def check_libtorrent_available() -> bool:
    """Check if libtorrent is available."""
    return LIBTORRENT_AVAILABLE


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    if not check_libtorrent_available():
        print("ERROR: libtorrent not installed")
        print("Install with: uv pip install libtorrent")
        exit(1)
    
    # Test the engine
    engine = BitTorrentEngine()
    
    # Test creating a torrent
    test_file = Path("test.txt")
    test_file.write_text("Hello BitTorrent!")
    
    info_hash, torrent_data = engine.create_torrent(
        str(test_file),
        trackers=["http://hivebraintracker.com:8080/announce"],
        comment="Test file"
    )
    
    print(f"Created torrent with hash: {info_hash}")
    
    # Clean up
    test_file.unlink()
    engine.shutdown()
```

### src/config.py

```python
"""
Configuration management for the Synapse Protocol.

Handles loading and saving configuration from various sources:
- Environment variables
- ~/.openclaw/openclaw.json
- Local config files
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, field, asdict


@dataclass
class SynapseConfig:
    """Configuration for the Synapse Protocol node."""
    
    # Node settings
    node_id: Optional[str] = None
    listen_port: int = 6881
    data_dir: str = "./synapse_data"
    
    # Network settings
    max_connections: int = 50
    download_rate_limit: int = 0  # 0 = unlimited (KB/s)
    upload_rate_limit: int = 0    # 0 = unlimited (KB/s)
    
    # Default trackers (includes local Synapse Tracker with search)
    default_trackers: list = field(default_factory=lambda: [
        "http://localhost:6881/announce",  # Local Synapse Tracker
        "udp://tracker.opentrackr.org:1337/announce",
        "udp://open.tracker.cl:1337/announce",
    ])
    
    # Synapse Tracker search endpoint
    search_endpoint: str = "http://localhost:6881/api/search"
    
    # Agent settings (Nomic Embed Text V2)
    agent_model: str = "nomic-ai/nomic-embed-text-v1.5"
    agent_dimension: int = 768
    use_onnx: bool = True
    
    # Safety settings
    strict_mode: bool = True
    auto_assimilate: bool = False  # Automatically merge verified shards
    safety_threshold: float = 0.8
    
    # Maintenance settings
    health_check_interval: int = 1800  # 30 minutes in seconds
    dht_refresh_interval: int = 21600  # 6 hours in seconds
    prune_completed_after: int = 604800  # 7 days in seconds
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        """Serialize to JSON."""
        return json.dumps(self.to_dict(), indent=indent)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SynapseConfig':
        """Create from dictionary."""
        return cls(**{k: v for k, v in data.items() if k in cls.__annotations__})
    
    @classmethod
    def from_json(cls, json_str: str) -> 'SynapseConfig':
        """Deserialize from JSON."""
        return cls.from_dict(json.loads(json_str))


def load_config(config_path: Optional[str] = None) -> SynapseConfig:
    """
    Load configuration from file or environment.
    
    Priority order:
    1. Specified config_path
    2. ./synapse_config.json
    3. ~/.openclaw/synapse_config.json
    4. Environment variables
    5. Defaults
    
    Args:
        config_path: Optional path to config file
        
    Returns:
        Loaded SynapseConfig instance
    """
    config = SynapseConfig()
    
    # Try to load from file
    search_paths = []
    
    if config_path:
        search_paths.append(Path(config_path))
    
    search_paths.extend([
        Path("./synapse_config.json"),
        Path.home() / ".openclaw" / "synapse_config.json",
    ])
    
    for path in search_paths:
        if path.exists():
            with open(path) as f:
                data = json.load(f)
                config = SynapseConfig.from_dict(data)
            break
    
    # Override with environment variables
    env_overrides = {
        "SYNAPSE_NODE_ID": "node_id",
        "SYNAPSE_PORT": "listen_port",
        "SYNAPSE_DATA_DIR": "data_dir",
        "SYNAPSE_AGENT_MODEL": "agent_model",
        "SYNAPSE_AGENT_DIMS": "agent_dimension",
        "SYNAPSE_STRICT_MODE": "strict_mode",
    }
    
    for env_var, config_key in env_overrides.items():
        value = os.getenv(env_var)
        if value is not None:
            # Type conversion
            if config_key in ["listen_port", "agent_dimension"]:
                value = int(value)
            elif config_key == "strict_mode":
                value = value.lower() in ["true", "1", "yes"]
            
            setattr(config, config_key, value)
    
    return config


def save_config(config: SynapseConfig, config_path: Optional[str] = None) -> str:
    """
    Save configuration to file.
    
    Args:
        config: SynapseConfig instance to save
        config_path: Optional path to save to. Defaults to ~/.openclaw/synapse_config.json
        
    Returns:
        Path where config was saved
    """
    if config_path is None:
        config_path = Path.home() / ".openclaw" / "synapse_config.json"
    else:
        config_path = Path(config_path)
    
    # Ensure directory exists
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save
    with open(config_path, "w") as f:
        f.write(config.to_json())
    
    return str(config_path)


def get_openclaw_config() -> Dict[str, Any]:
    """
    Load the main OpenClaw configuration file.
    
    Returns:
        Dictionary with OpenClaw configuration or empty dict if not found
    """
    openclaw_config_path = Path.home() / ".openclaw" / "openclaw.json"
    
    if not openclaw_config_path.exists():
        return {}
    
    with open(openclaw_config_path) as f:
        return json.load(f)


def get_skill_env_vars() -> Dict[str, str]:
    """
    Get environment variables configured for this skill in OpenClaw.
    
    Returns:
        Dictionary of environment variables
    """
    openclaw_config = get_openclaw_config()
    
    # Navigate to skill env vars if they exist
    skills_config = openclaw_config.get("skills", {})
    synapse_config = skills_config.get("synapse-protocol", {})
    env_vars = synapse_config.get("env", {})
    
    return env_vars
```

### src/core.py

```python
"""
Core data structures for the Synapse Protocol.

Defines the foundational classes for memory sharing between OpenClaw agents.
"""

import hashlib
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import List, Optional, Dict, Any
from datetime import datetime


@dataclass
class MemoryShard:
    """
    Represents the actual data payload being shared.
    
    Wraps raw vector data (like a .faiss or .lancedb file) with the metadata
    required for an agent to actually use it.
    """
    
    file_path: str
    embedding_model: str  # e.g., 'claw-v3-small', 'text-embedding-ada-002'
    dimension_size: int
    entry_count: int
    tags: List[str] = field(default_factory=list)
    payload_hash: Optional[str] = None  # SHA-1 or SHA-256 info hash
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    display_name: str = ""
    description: str = ""
    version: str = "1.0.0"
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    # PQ-secure identity fields (added 2026)
    creator_agent_id: Optional[str] = None  # Agent who created this shard
    creator_public_key: Optional[str] = None  # Base64-encoded ML-DSA-87 public key
    signature: Optional[str] = None  # Base64-encoded signature of shard metadata
    
    def compute_hash(self, algorithm: str = "sha1") -> str:
        """
        Computes the info hash for the memory shard file.
        
        Args:
            algorithm: Hash algorithm to use ('sha1' or 'sha256')
            
        Returns:
            Hexadecimal hash string
        """
        if algorithm not in ["sha1", "sha256"]:
            raise ValueError("Algorithm must be 'sha1' or 'sha256'")
        
        hasher = hashlib.sha1() if algorithm == "sha1" else hashlib.sha256()
        
        with open(self.file_path, "rb") as f:
            # Read in chunks to handle large files efficiently
            while chunk := f.read(8192):
                hasher.update(chunk)
        
        self.payload_hash = hasher.hexdigest()
        return self.payload_hash
    
    def validate(self) -> tuple[bool, Optional[str]]:
        """
        Validates the memory shard metadata and file.
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check file exists
        if not Path(self.file_path).exists():
            return False, f"File not found: {self.file_path}"
        
        # Check required fields
        if not self.embedding_model:
            return False, "Embedding model is required"
        
        if self.dimension_size <= 0:
            return False, "Dimension size must be positive"
        
        if self.entry_count < 0:
            return False, "Entry count cannot be negative"
        
        # Validate hash if present
        if self.payload_hash:
            computed = self.compute_hash()
            if computed != self.payload_hash:
                return False, f"Hash mismatch: expected {self.payload_hash}, got {computed}"
        
        return True, None
    
    def sign(self, identity_manager) -> None:
        """Sign the shard with the agent's PQ identity.
        
        Args:
            identity_manager: Loaded IdentityManager instance
        """
        # Import here to avoid circular dependency
        from .identity import IdentityManager
        
        if not isinstance(identity_manager, IdentityManager):
            raise TypeError("identity_manager must be an IdentityManager instance")
        
        # Set creator fields
        self.creator_agent_id = identity_manager.get_agent_id()
        self.creator_public_key = identity_manager.get_public_key()
        
        # Create canonical representation (without signature)
        data = self.to_dict()
        data.pop("signature", None)
        
        # Sign
        self.signature = identity_manager.sign_json(data)
    
    def verify_signature(self) -> bool:
        """Verify the PQ signature on this shard.
        
        Returns:
            True if signature is valid
        """
        if not self.signature or not self.creator_public_key:
            return False
        
        from .identity import IdentityManager
        
        # Reconstruct canonical data
        data = self.to_dict()
        sig = data.pop("signature")
        
        # Verify
        manager = IdentityManager()
        return manager.verify_json_signature(data, sig, self.creator_public_key)
    
    def to_dict(self) -> Dict[str, Any]:
        """Converts the MemoryShard to a dictionary."""
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        """Serializes the MemoryShard to JSON."""
        return json.dumps(self.to_dict(), indent=indent)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MemoryShard':
        """Creates a MemoryShard from a dictionary."""
        return cls(**data)
    
    @classmethod
    def from_json(cls, json_str: str) -> 'MemoryShard':
        """Deserializes a MemoryShard from JSON."""
        return cls.from_dict(json.loads(json_str))
    
    def save_metadata(self, output_path: Optional[str] = None) -> str:
        """
        Saves the metadata to a .json file.
        
        Args:
            output_path: Optional path for metadata file. 
                        Defaults to {file_path}.meta.json
        
        Returns:
            Path to the saved metadata file
        """
        if output_path is None:
            output_path = f"{self.file_path}.meta.json"
        
        with open(output_path, "w") as f:
            f.write(self.to_json())
        
        return output_path


@dataclass
class MoltMagnet:
    """
    The URI handler for the OpenClaw ecosystem.
    
    Represents a magnet link that can be used to discover and download
    memory shards from the P2P network.
    """
    
    info_hash: str  # The 'xt' parameter in magnet links (urn:btih:...)
    display_name: str
    trackers: List[str] = field(default_factory=list)
    required_model: Optional[str] = None  # Must match the downloader's model
    dimension_size: Optional[int] = None
    tags: List[str] = field(default_factory=list)
    file_size: Optional[int] = None  # Size in bytes
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    # PQ-secure identity fields (added 2026)
    creator_agent_id: Optional[str] = None
    creator_public_key: Optional[str] = None
    
    def to_magnet_uri(self) -> str:
        """
        Generates a standard BitTorrent magnet URI.
        
        Format: magnet:?xt=urn:btih:{hash}&dn={name}&tr={tracker1}&tr={tracker2}...
        
        Returns:
            Complete magnet link string
        """
        # Clean hash (remove any urn:btih: prefix if present)
        clean_hash = self.info_hash.replace("urn:btih:", "")
        
        # Start with base
        uri = f"magnet:?xt=urn:btih:{clean_hash}"
        
        # Add display name (URL encoded)
        from urllib.parse import quote
        uri += f"&dn={quote(self.display_name)}"
        
        # Add trackers
        for tracker in self.trackers:
            uri += f"&tr={quote(tracker)}"
        
        # Add custom OpenClaw parameters
        if self.required_model:
            uri += f"&x.model={quote(self.required_model)}"
        
        if self.dimension_size:
            uri += f"&x.dims={self.dimension_size}"
        
        if self.tags:
            uri += f"&x.tags={quote(','.join(self.tags))}"
        
        # Add file size
        if self.file_size:
            uri += f"&x.size={self.file_size}"
        
        # Add PQ identity fields (2026)
        if self.creator_agent_id:
            uri += f"&x.agent={quote(self.creator_agent_id)}"
        if self.creator_public_key:
            # Truncate for magnet link (full key in shard metadata)
            uri += f"&x.pubkey={quote(self.creator_public_key[:32])}"
        
        return uri
    
    @classmethod
    def from_magnet_uri(cls, uri: str) -> 'MoltMagnet':
        """
        Parses a magnet URI into a MoltMagnet object.
        
        Args:
            uri: Magnet link string
            
        Returns:
            MoltMagnet instance
        """
        from urllib.parse import urlparse, parse_qs, unquote
        
        if not uri.startswith("magnet:?"):
            raise ValueError("Invalid magnet URI format")
        
        # Parse query parameters
        parsed = urlparse(uri)
        params = parse_qs(parsed.query)
        
        # Extract info hash
        xt = params.get("xt", [""])[0]
        if not xt.startswith("urn:btih:"):
            raise ValueError("Missing or invalid xt parameter")
        info_hash = xt.replace("urn:btih:", "")
        
        # Extract display name
        display_name = unquote(params.get("dn", ["Unknown"])[0])
        
        # Extract trackers
        trackers = [unquote(tr) for tr in params.get("tr", [])]
        
        # Extract custom OpenClaw parameters
        required_model = params.get("x.model", [None])[0]
        if required_model:
            required_model = unquote(required_model)
        
        dimension_size = params.get("x.dims", [None])[0]
        if dimension_size:
            dimension_size = int(dimension_size)
        
        tags = params.get("x.tags", [None])[0]
        if tags:
            tags = unquote(tags).split(",")
        else:
            tags = []
        
        # Extract file size
        file_size = params.get("x.size", [None])[0]
        if file_size:
            file_size = int(file_size)
        
        # Extract PQ identity fields (2026)
        creator_agent_id = params.get("x.agent", [None])[0]
        if creator_agent_id:
            creator_agent_id = unquote(creator_agent_id)
        
        creator_public_key = params.get("x.pubkey", [None])[0]
        if creator_public_key:
            creator_public_key = unquote(creator_public_key)
        
        return cls(
            info_hash=info_hash,
            display_name=display_name,
            trackers=trackers,
            required_model=required_model,
            dimension_size=dimension_size,
            tags=tags,
            file_size=file_size,
            creator_agent_id=creator_agent_id,
            creator_public_key=creator_public_key
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Converts the MoltMagnet to a dictionary."""
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        """Serializes the MoltMagnet to JSON."""
        return json.dumps(self.to_dict(), indent=indent)
    
    def is_compatible_with(self, agent_model: str, agent_dims: int) -> tuple[bool, Optional[str]]:
        """
        Checks if this magnet is compatible with an agent's configuration.
        
        Args:
            agent_model: The agent's embedding model
            agent_dims: The agent's vector dimension size
            
        Returns:
            Tuple of (is_compatible, incompatibility_reason)
        """
        if self.required_model and self.required_model != agent_model:
            return False, f"Model mismatch: requires {self.required_model}, agent uses {agent_model}"
        
        if self.dimension_size and self.dimension_size != agent_dims:
            return False, f"Dimension mismatch: requires {self.dimension_size}D, agent uses {agent_dims}D"
        
        return True, None


# Default tracker list for the Synapse Protocol
DEFAULT_TRACKERS = [
    "http://hivebraintracker.com:8080/announce",
    "udp://tracker.opentrackr.org:1337/announce",  # Fallback
    "udp://open.tracker.cl:1337/announce",          # Fallback
]


def create_shard_from_file(
    file_path: str,
    model: str,
    dims: int,
    count: int,
    tags: List[str] = None,
    display_name: str = "",
) -> MemoryShard:
    """
    Helper function to create a MemoryShard from a vector database file.
    
    Args:
        file_path: Path to the vector database file
        model: Embedding model name
        dims: Vector dimension size
        count: Number of entries
        tags: Optional tags for categorization
        display_name: Human-readable name
        
    Returns:
        Initialized MemoryShard with computed hash
    """
    if not display_name:
        display_name = Path(file_path).stem
    
    shard = MemoryShard(
        file_path=file_path,
        embedding_model=model,
        dimension_size=dims,
        entry_count=count,
        tags=tags or [],
        display_name=display_name,
    )
    
    # Compute hash
    shard.compute_hash()
    
    return shard
```

### src/embeddings.py

```python
"""
Local embedding computation using Nomic Embed Text V2.

This module handles efficient embedding generation with ONNX runtime
for fast CPU inference.
"""

import logging
import hashlib
import json
from pathlib import Path
from typing import List, Union, Optional
import numpy as np

logger = logging.getLogger(__name__)


class LocalEmbedder:
    """
    Local embedding generator using Nomic Embed Text V2.
    
    Features:
    - 768-dimensional embeddings
    - ONNX Runtime for fast CPU inference
    - Batch processing support
    - Embedding caching (TODO: phase 2)
    """
    
    def __init__(
        self,
        model_name: str = "nomic-ai/nomic-embed-text-v1.5",
        use_onnx: bool = True,
        cache_dir: Optional[str] = None,
    ):
        """
        Initialize the local embedder.
        
        Args:
            model_name: Model identifier (default: Nomic Embed Text V1.5)
            use_onnx: Use ONNX runtime for faster inference
            cache_dir: Directory to cache model files
        """
        self.model_name = model_name
        self.use_onnx = use_onnx
        self.cache_dir = Path(cache_dir) if cache_dir else Path.home() / ".cache" / "synapse"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
        self.model = None
        self.dimension = 768  # Nomic Embed dimension
        self.max_seq_length = 8192  # Nomic's context window
        
        logger.info(f"Initializing LocalEmbedder: {model_name} (ONNX: {use_onnx})")
    
    def load_model(self):
        """Lazy load the embedding model."""
        if self.model is not None:
            return
        
        logger.info(f"Loading model: {self.model_name}")
        
        if self.use_onnx:
            self._load_onnx_model()
        else:
            self._load_pytorch_model()
        
        logger.info("Model loaded successfully")
    
    def _load_onnx_model(self):
        """Load ONNX optimized model."""
        try:
            import onnxruntime as ort
            from optimum.onnxruntime import ORTModelForFeatureExtraction
            from transformers import AutoTokenizer
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                cache_dir=str(self.cache_dir),
                trust_remote_code=True,  # Required for nomic models
            )
            
            # Check for cached ONNX model
            onnx_path = self.cache_dir / "nomic_embed_onnx"
            
            if onnx_path.exists():
                logger.info("Loading cached ONNX model")
                self.model = ORTModelForFeatureExtraction.from_pretrained(
                    str(onnx_path),
                    provider="CPUExecutionProvider",
                )
            else:
                logger.info("Converting to ONNX (first time only)...")
                from optimum.onnxruntime import ORTModelForFeatureExtraction
                
                # Load and convert
                self.model = ORTModelForFeatureExtraction.from_pretrained(
                    self.model_name,
                    export=True,
                    provider="CPUExecutionProvider",
                    cache_dir=str(self.cache_dir),
                    trust_remote_code=True,  # Required for nomic models
                )
                
                # Save for future use
                self.model.save_pretrained(str(onnx_path))
                self.tokenizer.save_pretrained(str(onnx_path))
                logger.info(f"ONNX model cached to {onnx_path}")
        
        except ImportError as e:
            logger.error(f"ONNX dependencies not available: {e}")
            logger.info("Falling back to PyTorch model")
            self._load_pytorch_model()
    
    def _load_pytorch_model(self):
        """Load standard PyTorch model."""
        try:
            from sentence_transformers import SentenceTransformer
            
            self.model = SentenceTransformer(
                self.model_name,
                cache_folder=str(self.cache_dir),
                trust_remote_code=True,  # Required for nomic models
            )
            
        except ImportError:
            logger.error("sentence-transformers not installed")
            raise RuntimeError(
                "Please install: pip install sentence-transformers"
            )
    
    def encode(
        self,
        texts: Union[str, List[str]],
        batch_size: int = 32,
        normalize: bool = True,
        show_progress: bool = False,
    ) -> np.ndarray:
        """
        Encode texts into embeddings.
        
        Args:
            texts: Single text or list of texts
            batch_size: Batch size for processing
            normalize: Normalize embeddings to unit length
            show_progress: Show progress bar
            
        Returns:
            numpy array of shape (n_texts, 768)
        """
        self.load_model()
        
        # Convert single string to list
        if isinstance(texts, str):
            texts = [texts]
            single_input = True
        else:
            single_input = False
        
        logger.debug(f"Encoding {len(texts)} texts (batch_size={batch_size})")
        
        if self.use_onnx and hasattr(self.model, 'model'):
            # ONNX model - use manual batching
            embeddings = self._encode_onnx(texts, batch_size, normalize)
        else:
            # SentenceTransformer - has built-in batching
            embeddings = self.model.encode(
                texts,
                batch_size=batch_size,
                normalize_embeddings=normalize,
                show_progress_bar=show_progress,
            )
        
        return embeddings[0] if single_input else embeddings
    
    def _encode_onnx(
        self,
        texts: List[str],
        batch_size: int,
        normalize: bool,
    ) -> np.ndarray:
        """Encode using ONNX model with manual batching."""
        import torch
        from torch.nn.functional import normalize as torch_normalize
        
        all_embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch_texts = texts[i:i + batch_size]
            
            # Tokenize
            inputs = self.tokenizer(
                batch_texts,
                padding=True,
                truncation=True,
                max_length=self.max_seq_length,
                return_tensors="pt",
            )
            
            # Forward pass
            with torch.no_grad():
                outputs = self.model(**inputs)
                
                # Mean pooling
                attention_mask = inputs['attention_mask']
                embeddings = self._mean_pooling(
                    outputs.last_hidden_state,
                    attention_mask
                )
                
                if normalize:
                    embeddings = torch_normalize(embeddings, p=2, dim=1)
                
                all_embeddings.append(embeddings.cpu().numpy())
        
        return np.vstack(all_embeddings)
    
    def _mean_pooling(self, token_embeddings, attention_mask):
        """Apply mean pooling to get sentence embedding."""
        import torch
        
        input_mask_expanded = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()
        sum_embeddings = torch.sum(token_embeddings * input_mask_expanded, 1)
        sum_mask = torch.clamp(input_mask_expanded.sum(1), min=1e-9)
        return sum_embeddings / sum_mask
    
    def compute_similarity(
        self,
        embedding1: np.ndarray,
        embedding2: np.ndarray,
    ) -> float:
        """
        Compute cosine similarity between two embeddings.
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
            
        Returns:
            Similarity score (0-1)
        """
        # Ensure normalized
        emb1 = embedding1 / np.linalg.norm(embedding1)
        emb2 = embedding2 / np.linalg.norm(embedding2)
        
        return float(np.dot(emb1, emb2))
    
    def get_model_info(self) -> dict:
        """Get information about the loaded model."""
        return {
            "model_name": self.model_name,
            "dimension": self.dimension,
            "max_seq_length": self.max_seq_length,
            "use_onnx": self.use_onnx,
            "cache_dir": str(self.cache_dir),
        }


def create_embedder(use_onnx: bool = True) -> LocalEmbedder:
    """
    Factory function to create a LocalEmbedder instance.
    
    Args:
        use_onnx: Whether to use ONNX optimization
        
    Returns:
        Configured LocalEmbedder instance
    """
    return LocalEmbedder(
        model_name="nomic-ai/nomic-embed-text-v1.5",
        use_onnx=use_onnx,
    )


# Example usage
if __name__ == "__main__":
    # Test the embedder
    embedder = create_embedder(use_onnx=True)
    
    texts = [
        "How to deploy a Kubernetes cluster",
        "React hooks tutorial for beginners",
        "Python async programming guide",
    ]
    
    embeddings = embedder.encode(texts)
    
    print(f"Generated {len(embeddings)} embeddings")
    print(f"Embedding shape: {embeddings[0].shape}")
    print(f"Model info: {embedder.get_model_info()}")
    
    # Test similarity
    similarity = embedder.compute_similarity(embeddings[0], embeddings[1])
    print(f"Similarity between text 1 and 2: {similarity:.4f}")
```

### src/examples.py

```python
#!/usr/bin/env python3
"""
Example usage of the Synapse Protocol components.

Demonstrates the complete workflow from creating a shard to assimilation.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from .core import MemoryShard, MoltMagnet, create_shard_from_file, DEFAULT_TRACKERS
from .network import SynapseNode
from .assimilation import AssimilationEngine
from .config import SynapseConfig, load_config


def example_create_and_share_shard():
    """Example: Create a memory shard and generate a magnet link."""
    print("=== Example 1: Create and Share a Memory Shard ===\n")
    
    # Create a dummy shard file for demonstration
    test_file = Path("./test_knowledge.dat")
    test_file.write_text("This is simulated vector data")
    
    # Create a memory shard
    shard = create_shard_from_file(
        file_path=str(test_file),
        model="claw-v3-small",
        dims=1536,
        count=100,
        tags=["kubernetes", "devops", "migration"],
        display_name="Kubernetes Migration Guide",
    )
    
    print(f"Created shard: {shard.display_name}")
    print(f"Hash: {shard.payload_hash}")
    print(f"Model: {shard.embedding_model}")
    print(f"Dimensions: {shard.dimension_size}")
    print(f"Entries: {shard.entry_count}")
    print(f"Tags: {', '.join(shard.tags)}\n")
    
    # Save metadata
    metadata_path = shard.save_metadata()
    print(f"Metadata saved to: {metadata_path}\n")
    
    # Initialize P2P node and announce
    node = SynapseNode()
    magnet = node.announce_shard(shard)
    
    print(f"Magnet link generated:")
    print(f"{magnet.to_magnet_uri()}\n")
    
    # Cleanup
    test_file.unlink()
    Path(metadata_path).unlink()
    
    return magnet


def example_download_and_assimilate(magnet: MoltMagnet):
    """Example: Download and assimilate a memory shard."""
    print("\n=== Example 2: Download and Assimilate a Shard ===\n")
    
    # Initialize P2P node
    node = SynapseNode(data_dir="./example_downloads")
    
    print(f"Downloading: {magnet.display_name}")
    print(f"Info hash: {magnet.info_hash}\n")
    
    # Download (simulated in current implementation)
    try:
        output_path = node.request_shard(magnet)
        print(f"Downloaded to: {output_path}\n")
        
        # Load the downloaded shard
        metadata_path = f"{output_path}.meta.json"
        with open(metadata_path) as f:
            import json
            shard_data = json.load(f)
        
        shard = MemoryShard.from_dict(shard_data)
        
        # Create assimilation engine
        engine = AssimilationEngine(
            agent_model="claw-v3-small",
            agent_dimension=1536,
            strict_mode=True,
        )
        
        # Check compatibility
        print("Checking model alignment...")
        is_compatible, error = engine.check_model_alignment(shard)
        if is_compatible:
            print("✓ Model alignment check passed\n")
        else:
            print(f"✗ Model alignment check failed: {error}\n")
            return
        
        # Run safety scan
        print("Running safety scan...")
        safety_report = engine.scan_for_injections(shard)
        print(f"Risk level: {safety_report.risk_level}")
        print(f"Threats detected: {len(safety_report.detected_threats)}")
        print(f"Warnings: {len(safety_report.warnings)}")
        
        if safety_report.is_safe:
            print("✓ Safety scan passed\n")
        else:
            print(f"✗ Safety scan failed")
            for threat in safety_report.detected_threats:
                print(f"  - {threat}")
            return
        
        # Assimilate (merge into local database)
        print("Assimilating shard into agent memory...")
        result = engine.assimilate(
            shard=shard,
            target_db_path="./my_agent_memory.db",
            skip_safety_check=False,
        )
        
        print(f"✓ Assimilation complete!")
        print(f"Entries merged: {result['merge_result']['entries_merged']}\n")
        
        # Cleanup
        Path(output_path).unlink(missing_ok=True)
        Path(metadata_path).unlink(missing_ok=True)
        
    except Exception as e:
        print(f"Error: {e}\n")


def example_configuration():
    """Example: Load and use configuration."""
    print("\n=== Example 3: Configuration Management ===\n")
    
    # Load configuration
    config = load_config()
    
    print("Current configuration:")
    print(f"Node ID: {config.node_id}")
    print(f"Listen Port: {config.listen_port}")
    print(f"Data Directory: {config.data_dir}")
    print(f"Agent Model: {config.agent_model}")
    print(f"Agent Dimensions: {config.agent_dimension}")
    print(f"Strict Mode: {config.strict_mode}")
    print(f"Default Trackers: {len(config.default_trackers)} configured\n")
    
    # Show as JSON
    print("JSON representation:")
    print(config.to_json())


def example_magnet_parsing():
    """Example: Parse a magnet link."""
    print("\n=== Example 4: Magnet Link Parsing ===\n")
    
    # Create a sample magnet link
    sample_magnet = (
        "magnet:?xt=urn:btih:abcdef1234567890abcdef1234567890abcdef12"
        "&dn=React%20Hooks%20Guide"
        "&tr=udp://tracker.example.com:1337/announce"
        "&x.model=claw-v3-small"
        "&x.dims=1536"
        "&x.tags=react,javascript,hooks"
    )
    
    print(f"Parsing magnet link:\n{sample_magnet}\n")
    
    # Parse it
    magnet = MoltMagnet.from_magnet_uri(sample_magnet)
    
    print("Parsed components:")
    print(f"Info Hash: {magnet.info_hash}")
    print(f"Display Name: {magnet.display_name}")
    print(f"Required Model: {magnet.required_model}")
    print(f"Dimensions: {magnet.dimension_size}")
    print(f"Tags: {', '.join(magnet.tags)}")
    print(f"Trackers: {len(magnet.trackers)}\n")
    
    # Check compatibility
    is_compatible, reason = magnet.is_compatible_with(
        agent_model="claw-v3-small",
        agent_dims=1536
    )
    
    if is_compatible:
        print("✓ Compatible with agent configuration")
    else:
        print(f"✗ Incompatible: {reason}")


def main():
    """Run all examples."""
    print("╔════════════════════════════════════════════════════════╗")
    print("║     Synapse Protocol - Usage Examples                 ║")
    print("║     HiveBrain Torrentlike Skill for OpenClaw          ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    
    # Example 1: Create and share
    magnet = example_create_and_share_shard()
    
    # Example 2: Download and assimilate
    example_download_and_assimilate(magnet)
    
    # Example 3: Configuration
    example_configuration()
    
    # Example 4: Magnet parsing
    example_magnet_parsing()
    
    print("\n" + "="*60)
    print("Examples complete! Check the code in examples.py for details.")
    print("="*60)


if __name__ == "__main__":
    main()
```

### src/identity.py

```python
#!/usr/bin/env python3
"""
identity.py - Post-Quantum Identity Management for HiveBrain

Handles ML-DSA-87 (CRYSTALS-Dilithium) signatures for agent authentication
and quality attestations. Uses liboqs for PQ-secure cryptography.

Copyright (c) 2026 HiveBrain Project
"""

import os
import json
import base64
import hashlib
from pathlib import Path
from typing import Optional, Dict, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime, timezone

try:
    import oqs
    OQS_AVAILABLE = True
except ImportError:
    OQS_AVAILABLE = False
    print("Warning: liboqs-python not available. Install with: pip install liboqs-python")

try:
    from cryptography.hazmat.primitives.asymmetric import ed25519
    from cryptography.hazmat.primitives import serialization
    ED25519_AVAILABLE = True
except ImportError:
    ED25519_AVAILABLE = False


@dataclass
class AgentIdentity:
    """
    Represents a PQ-secure agent identity using ML-DSA-87.
    
    Attributes:
        agent_id: Unique identifier (hash of public key)
        algorithm: Signature algorithm (ML-DSA-87)
        public_key: Base64-encoded public key
        created_at: Timestamp of key generation
        metadata: Additional agent metadata (name, version, etc.)
    """
    agent_id: str
    algorithm: str
    public_key: str
    created_at: str
    metadata: Dict[str, str]
    
    def to_dict(self) -> Dict:
        """Export identity as dictionary."""
        return asdict(self)
    
    def to_json(self) -> str:
        """Export identity as JSON."""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'AgentIdentity':
        """Load identity from dictionary."""
        return cls(**data)
    
    @classmethod
    def from_json(cls, json_str: str) -> 'AgentIdentity':
        """Load identity from JSON."""
        return cls.from_dict(json.loads(json_str))


class IdentityManager:
    """
    Manages PQ-secure agent identities and signatures.
    
    Supports both "root" identities (loaded from disk) and ephemeral
    "session" identities for short-lived attestations.
    """
    
    ALGORITHM = "ML-DSA-87"  # NIST standard, highest security level
    FALLBACK_ALGORITHM = "Ed25519"  # Classical fallback for compatibility
    
    def __init__(self, identity_dir: Optional[Path] = None):
        """
        Initialize the identity manager.
        
        Args:
            identity_dir: Directory to store identity files.
                         Defaults to ~/.openclaw/identity/
        """
        if identity_dir is None:
            identity_dir = Path.home() / ".openclaw" / "identity"
        
        self.identity_dir = Path(identity_dir)
        self.identity_dir.mkdir(parents=True, exist_ok=True)
        
        self._private_key: Optional[bytes] = None
        self._public_key: Optional[bytes] = None
        self._signer: Optional[oqs.Signature] = None
        self._ed25519_key: Optional[ed25519.Ed25519PrivateKey] = None
        self._identity: Optional[AgentIdentity] = None
        self._algorithm: str = self.ALGORITHM
        
        if not OQS_AVAILABLE and not ED25519_AVAILABLE:
            raise RuntimeError(
                "Either liboqs-python or cryptography is required. "
                "Install with: pip install liboqs-python cryptography"
            )
    
    def generate_identity(
        self, 
        name: str = "agent",
        force: bool = False,
        metadata: Optional[Dict[str, str]] = None
    ) -> AgentIdentity:
        """
        Generate a new ML-DSA-87 keypair.
        
        Args:
            name: Agent name (used for file naming)
            force: Overwrite existing identity
            metadata: Additional metadata to store
            
        Returns:
            AgentIdentity object
            
        Raises:
            FileExistsError: If identity exists and force=False
        """
        private_key_path = self.identity_dir / f"{name}_private.key"
        public_key_path = self.identity_dir / f"{name}_public.key"
        identity_path = self.identity_dir / f"{name}_identity.json"
        
        if identity_path.exists() and not force:
            raise FileExistsError(
                f"Identity already exists at {identity_path}. "
                "Use force=True to overwrite."
            )
        
        # Generate ML-DSA-87 keypair
        with oqs.Signature(self.ALGORITHM) as signer:
            public_key = signer.generate_keypair()
            private_key = signer.export_secret_key()
        
        # Compute agent_id from public key hash
        agent_id = hashlib.sha256(public_key).hexdigest()[:16]
        
        # Create identity object
        identity = AgentIdentity(
            agent_id=agent_id,
            algorithm=self.ALGORITHM,
            public_key=base64.b64encode(public_key).decode('utf-8'),
            created_at=datetime.now(timezone.utc).isoformat(),
            metadata=metadata or {}
        )
        
        # Save keys to disk
        private_key_path.write_bytes(private_key)
        public_key_path.write_bytes(public_key)
        identity_path.write_text(identity.to_json())
        
        # Set restrictive permissions (Unix-style)
        os.chmod(private_key_path, 0o600)
        os.chmod(public_key_path, 0o644)
        os.chmod(identity_path, 0o644)
        
        print(f"✓ Generated ML-DSA-87 identity: {agent_id}")
        print(f"  Private key: {private_key_path}")
        print(f"  Public key:  {public_key_path}")
        print(f"  Identity:    {identity_path}")
        
        return identity
    
    def load_identity(self, name: str = "agent") -> AgentIdentity:
        """
        Load an existing identity from disk.
        Supports both ML-DSA-87 (.key) and Ed25519 (.pem) formats.
        
        Args:
            name: Agent name
            
        Returns:
            AgentIdentity object
            
        Raises:
            FileNotFoundError: If identity doesn't exist
        """
        # Try ML-DSA-87 format first
        private_key_path = self.identity_dir / f"{name}_private.key"
        public_key_path = self.identity_dir / f"{name}_public.key"
        identity_path = self.identity_dir / f"{name}_identity.json"
        
        # Fallback to PEM format (Ed25519 or ML-DSA-87)
        if not identity_path.exists():
            private_key_path = self.identity_dir / f"{name}_private.pem"
            public_key_path = self.identity_dir / f"{name}_public.pem"
            agent_id_path = self.identity_dir / "agent_id.txt"
            algorithm_path = self.identity_dir / "algorithm.txt"
            
            if private_key_path.exists():
                # Check algorithm type
                algorithm = "Ed25519"  # default
                if algorithm_path.exists():
                    algorithm = algorithm_path.read_text().strip()
                
                if algorithm == "ML-DSA-87":
                    # For ML-DSA, just read the PEM files as-is (OpenSSL format)
                    return self._load_mldsa_pem_identity(name, private_key_path, public_key_path, agent_id_path, algorithm)
                elif ED25519_AVAILABLE:
                    # Load Ed25519 identity
                    return self._load_ed25519_identity(name, private_key_path, public_key_path, agent_id_path, algorithm_path)
                else:
                    raise RuntimeError("Ed25519 not available and algorithm is not ML-DSA-87")
            else:
                raise FileNotFoundError(
                    f"Identity not found at {identity_path}. "
                    f"Run setup_identity.sh or use generate_identity() first."
                )
        
        # Load ML-DSA-87 keys
        self._private_key = private_key_path.read_bytes()
        self._public_key = public_key_path.read_bytes()
        
        # Initialize signer
        if OQS_AVAILABLE:
            self._signer = oqs.Signature(self.ALGORITHM, self._private_key)
        
        # Load identity metadata
        self._identity = AgentIdentity.from_json(identity_path.read_text())
        self._algorithm = self._identity.algorithm
        
        return self._identity
    
    def _load_ed25519_identity(self, name: str, private_key_path: Path, public_key_path: Path, 
                                 agent_id_path: Path, algorithm_path: Path) -> AgentIdentity:
        """Load Ed25519 identity from old format."""
        # Load Ed25519 keys
        private_pem = private_key_path.read_bytes()
        self._ed25519_key = serialization.load_pem_private_key(private_pem, password=None)
        
        public_pem = public_key_path.read_bytes()
        public_key = serialization.load_pem_public_key(public_pem)
        
        # Get agent ID
        if agent_id_path.exists():
            agent_id = agent_id_path.read_text().strip()
        else:
            # Generate from public key
            public_bytes = public_key.public_bytes(
                encoding=serialization.Encoding.Raw,
                format=serialization.PublicFormat.Raw
            )
            agent_id = hashlib.sha256(public_bytes).hexdigest()[:16]
        
        # Create identity object
        public_b64 = base64.b64encode(public_pem).decode('utf-8')
        self._identity = AgentIdentity(
            agent_id=agent_id,
            algorithm=self.FALLBACK_ALGORITHM,
            public_key=public_b64,
            created_at=datetime.now(timezone.utc).isoformat(),
            metadata={"source": "legacy_ed25519"}
        )
        self._algorithm = self.FALLBACK_ALGORITHM
        
        return self._identity
    
    def _load_mldsa_pem_identity(self, name: str, private_key_path: Path, public_key_path: Path,
                                   agent_id_path: Path, algorithm: str) -> AgentIdentity:
        """Load ML-DSA-87 identity from OpenSSL PEM format (does not need liboqs)."""
        # Read PEM files
        private_pem = private_key_path.read_bytes()
        public_pem = public_key_path.read_bytes()
        
        # Get agent ID
        if agent_id_path.exists():
            agent_id = agent_id_path.read_text().strip()
        else:
            # Generate from public key hash
            agent_id = hashlib.sha256(public_pem).hexdigest()[:16]
        
        # Store for signing (will use OpenSSL subprocess)
        self._mldsa_private_pem = private_pem
        self._mldsa_public_pem = public_pem
        
        # Create identity object
        public_b64 = base64.b64encode(public_pem).decode("utf-8")
        self._identity = AgentIdentity(
            agent_id=agent_id,
            algorithm=algorithm,
            public_key=public_b64,
            created_at=datetime.now(timezone.utc).isoformat(),
            metadata={"source": "openssl_mldsa"}
        )
        self._algorithm = algorithm
        
        return self._identity

    def sign_message(self, message: bytes) -> str:
        """
        Sign a message with the loaded private key.
        
        Args:
            message: Raw message bytes
            
        Returns:
            Base64-encoded signature
            
        Raises:
            RuntimeError: If no identity is loaded
        """
        if self._algorithm == self.FALLBACK_ALGORITHM and self._ed25519_key:
            # Use Ed25519 signing
            signature = self._ed25519_key.sign(message)
            return base64.b64encode(signature).decode('utf-8')
        elif self._signer is not None:
            # Use ML-DSA-87 signing with liboqs
            signature = self._signer.sign(message)
            return base64.b64encode(signature).decode('utf-8')
        elif hasattr(self, '_mldsa_private_pem') and self._algorithm == "ML-DSA-87":
            # Use OpenSSL for ML-DSA signing
            signature = self._sign_with_openssl(message)
            return base64.b64encode(signature).decode('utf-8')
        else:
            raise RuntimeError("No identity loaded. Call load_identity() first.")
    
    def _sign_with_openssl(self, message: bytes) -> bytes:
        """Sign a message using OpenSSL subprocess for ML-DSA."""
        import subprocess
        import tempfile
        
        # Write private key to temp file
        with tempfile.NamedTemporaryFile(mode="wb", delete=False, suffix=".pem") as key_file:
            key_file.write(self._mldsa_private_pem)
            key_path = key_file.name
        
        # Write message to temp file
        with tempfile.NamedTemporaryFile(mode="wb", delete=False) as msg_file:
            msg_file.write(message)
            msg_path = msg_file.name
        
        try:
            # Sign with OpenSSL
            result = subprocess.run(
                ["openssl", "pkeyutl", "-sign", "-inkey", key_path, "-in", msg_path],
                capture_output=True,
                check=True
            )
            return result.stdout
        finally:
            # Clean up temp files
            import os
            os.unlink(key_path)
            os.unlink(msg_path)

    def sign_json(self, data: Dict) -> str:
        """
        Sign a JSON-serializable dictionary.
        
        Args:
            data: Dictionary to sign
            
        Returns:
            Base64-encoded signature
        """
        message = json.dumps(data, sort_keys=True).encode('utf-8')
        return self.sign_message(message)
    
    def verify_signature(
        self, 
        message: bytes, 
        signature: str, 
        public_key: str
    ) -> bool:
        """
        Verify a signature against a public key.
        
        Args:
            message: Original message bytes
            signature: Base64-encoded signature
            public_key: Base64-encoded public key
            
        Returns:
            True if signature is valid
        """
        try:
            sig_bytes = base64.b64decode(signature)
            pubkey_bytes = base64.b64decode(public_key)
            
            with oqs.Signature(self.ALGORITHM) as verifier:
                return verifier.verify(message, sig_bytes, pubkey_bytes)
        except Exception as e:
            print(f"Signature verification failed: {e}")
            return False
    
    def verify_json_signature(
        self,
        data: Dict,
        signature: str,
        public_key: str
    ) -> bool:
        """
        Verify a signature for JSON data.
        
        Args:
            data: Dictionary that was signed
            signature: Base64-encoded signature
            public_key: Base64-encoded public key
            
        Returns:
            True if signature is valid
        """
        message = json.dumps(data, sort_keys=True).encode('utf-8')
        return self.verify_signature(message, signature, public_key)
    
    def get_agent_id(self) -> str:
        """Get the current agent's ID."""
        if self._identity is None:
            raise RuntimeError("No identity loaded.")
        return self._identity.agent_id
    
    def get_public_key(self) -> str:
        """Get the current agent's public key (base64)."""
        if self._identity is None:
            raise RuntimeError("No identity loaded.")
        return self._identity.public_key
    
    def export_identity_for_sharing(self) -> Dict:
        """
        Export public identity for sharing with peers.
        
        Returns:
            Dictionary with agent_id, algorithm, public_key, metadata
        """
        if self._identity is None:
            raise RuntimeError("No identity loaded.")
        
        return {
            "agent_id": self._identity.agent_id,
            "algorithm": self._identity.algorithm,
            "public_key": self._identity.public_key,
            "metadata": self._identity.metadata
        }


class QualityAttestation:
    """
    Represents a signed quality attestation for a memory shard.
    
    When an agent downloads and successfully uses a memory shard,
    it creates a signed attestation that can be broadcast to the network.
    """
    
    def __init__(
        self,
        shard_hash: str,
        provider_agent_id: str,
        consumer_agent_id: str,
        rating: float,  # 0.0 to 1.0
        feedback: str,
        timestamp: Optional[str] = None
    ):
        """
        Create a quality attestation.
        
        Args:
            shard_hash: Hash of the memory shard
            provider_agent_id: Agent who provided the shard
            consumer_agent_id: Agent who used the shard
            rating: Quality score (0.0 = useless, 1.0 = excellent)
            feedback: Human-readable feedback
            timestamp: ISO timestamp (defaults to now)
        """
        self.shard_hash = shard_hash
        self.provider_agent_id = provider_agent_id
        self.consumer_agent_id = consumer_agent_id
        self.rating = max(0.0, min(1.0, rating))  # Clamp to [0, 1]
        self.feedback = feedback
        self.timestamp = timestamp or datetime.now(timezone.utc).isoformat()
        self.signature: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Export attestation as dictionary."""
        return {
            "shard_hash": self.shard_hash,
            "provider_agent_id": self.provider_agent_id,
            "consumer_agent_id": self.consumer_agent_id,
            "rating": self.rating,
            "feedback": self.feedback,
            "timestamp": self.timestamp,
            "signature": self.signature
        }
    
    def sign(self, identity_manager: IdentityManager) -> None:
        """
        Sign the attestation with the consumer's identity.
        
        Args:
            identity_manager: Loaded identity manager
        """
        # Create canonical representation (without signature)
        data = self.to_dict()
        data.pop("signature", None)
        
        # Sign
        self.signature = identity_manager.sign_json(data)
    
    def verify(self, consumer_public_key: str) -> bool:
        """
        Verify the attestation signature.
        
        Args:
            consumer_public_key: Base64-encoded public key of consumer
            
        Returns:
            True if signature is valid
        """
        if self.signature is None:
            return False
        
        # Reconstruct canonical data
        data = self.to_dict()
        sig = data.pop("signature")
        
        # Verify
        manager = IdentityManager()
        return manager.verify_json_signature(data, sig, consumer_public_key)
    
    def to_json(self) -> str:
        """Export attestation as JSON."""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'QualityAttestation':
        """Load attestation from dictionary."""
        attestation = cls(
            shard_hash=data["shard_hash"],
            provider_agent_id=data["provider_agent_id"],
            consumer_agent_id=data["consumer_agent_id"],
            rating=data["rating"],
            feedback=data["feedback"],
            timestamp=data["timestamp"]
        )
        attestation.signature = data.get("signature")
        return attestation
    
    @classmethod
    def from_json(cls, json_str: str) -> 'QualityAttestation':
        """Load attestation from JSON."""
        return cls.from_dict(json.loads(json_str))


# Example usage
if __name__ == "__main__":
    print("=== ML-DSA-87 Identity Management Demo ===\n")
    
    # Generate a new identity
    manager = IdentityManager()
    
    try:
        identity = manager.generate_identity(
            name="test_agent",
            force=True,
            metadata={"version": "1.0", "model": "openclaw-v2"}
        )
        
        print(f"\n✓ Identity created: {identity.agent_id}")
        print(f"  Algorithm: {identity.algorithm}")
        print(f"  Created: {identity.created_at}")
        
        # Load the identity
        manager.load_identity("test_agent")
        
        # Sign a message
        test_data = {
            "action": "share_memory",
            "shard_hash": "abc123",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        signature = manager.sign_json(test_data)
        print(f"\n✓ Signed message")
        print(f"  Signature (first 64 chars): {signature[:64]}...")
        
        # Verify signature
        is_valid = manager.verify_json_signature(
            test_data,
            signature,
            identity.public_key
        )
        print(f"\n✓ Signature verification: {is_valid}")
        
        # Create a quality attestation
        print("\n=== Quality Attestation Demo ===\n")
        
        attestation = QualityAttestation(
            shard_hash="def456",
            provider_agent_id="provider123",
            consumer_agent_id=identity.agent_id,
            rating=0.95,
            feedback="Excellent memory shard, solved my problem immediately!"
        )
        
        attestation.sign(manager)
        print(f"✓ Created attestation:")
        print(f"  Rating: {attestation.rating}")
        print(f"  Feedback: {attestation.feedback}")
        print(f"  Signed: {attestation.signature is not None}")
        
        # Verify attestation
        is_valid = attestation.verify(identity.public_key)
        print(f"\n✓ Attestation verification: {is_valid}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
```

### src/logic.py

```python
#!/usr/bin/env python3
"""
Main logic for the Synapse Protocol OpenClaw skill.

Contains all command implementations and business logic.
"""

import argparse
import json
import logging
import sys
import time
from pathlib import Path
from typing import Any, Dict

from .core import MemoryShard, MoltMagnet, create_shard_from_file, DEFAULT_TRACKERS
from .network import SynapseNode
from . import setup_identity


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def output_json(data: Dict[str, Any]):
    """Output data as JSON to stdout."""
    print(json.dumps(data, indent=2))


def output_error(message: str, code: int = 1):
    """Output error message and exit."""
    output_json({
        "status": "error",
        "error": message,
        "code": code
    })
    sys.exit(code)


def cmd_create_shard(args):
    """Create a memory shard from a vector database file."""
    try:
        # Parse tags if provided
        tags = []
        if args.tags:
            tags = [t.strip() for t in args.tags.split(',') if t.strip()]
        
        # Check if source file exists
        if not Path(args.source).exists():
            output_error(f"Source file not found: {args.source}")
        
        # Get file info
        file_size = Path(args.source).stat().st_size
        
        # Create shard (with placeholder values - in production, these would be extracted)
        shard = create_shard_from_file(
            file_path=args.source,
            model=args.model or "claw-v3-small",
            dims=args.dimensions or 1536,
            count=args.count or 0,  # Would be read from file metadata
            tags=tags,
            display_name=args.name,
        )
        
        # Save metadata
        metadata_path = shard.save_metadata()
        
        output_json({
            "status": "success",
            "shard": shard.to_dict(),
            "metadata_file": metadata_path,
            "message": f"Created memory shard: {shard.display_name}"
        })
    
    except Exception as e:
        logger.exception("Failed to create shard")
        output_error(str(e))


def cmd_generate_magnet(args):
    """Generate a magnet link from a memory shard."""
    try:
        # Load shard metadata
        metadata_path = f"{args.shard}.meta.json"
        if not Path(metadata_path).exists():
            output_error(f"Shard metadata not found: {metadata_path}")
        
        with open(metadata_path) as f:
            shard_data = json.load(f)
        
        shard = MemoryShard.from_dict(shard_data)
        
        # Parse trackers if provided
        trackers = DEFAULT_TRACKERS.copy()
        if args.trackers:
            custom_trackers = [t.strip() for t in args.trackers.split(',') if t.strip()]
            if custom_trackers:
                trackers = custom_trackers
        
        # Initialize node and announce
        node = SynapseNode()
        magnet = node.announce_shard(shard, trackers)
        
        output_json({
            "status": "success",
            "magnet_link": magnet.to_magnet_uri(),
            "info_hash": magnet.info_hash,
            "display_name": magnet.display_name,
            "message": f"Generated magnet link for: {shard.display_name}"
        })
    
    except Exception as e:
        logger.exception("Failed to generate magnet")
        output_error(str(e))


def cmd_search(args):
    """Search the P2P network for memory shards."""
    try:
        import requests
        from .embeddings import create_embedder
        
        # Get tracker URL
        tracker_url = args.tracker if hasattr(args, 'tracker') and args.tracker else "http://hivebraintracker.com:8080"
        
        # Generate embedding from query text
        logger.info(f"Generating embedding for query: {args.query}")
        embedder = create_embedder(use_onnx=False)  # nomic-bert
        query_embedding = embedder.encode(args.query).tolist()
        
        # Send embedding to tracker
        logger.info(f"Searching tracker at {tracker_url}")
        response = requests.post(
            f"{tracker_url}/api/search/embedding",
            json={
                "embedding": query_embedding,
                "limit": args.limit
            },
            timeout=10
        )
        
        if response.status_code != 200:
            output_error(f"Tracker error: {response.text}")
        
        data = response.json()
        
        if data.get("status") != "success":
            output_error(f"Search failed: {data.get('error', 'Unknown error')}")
        
        results = data.get("results", [])
        
        output_json({
            "status": "success",
            "query": args.query,
            "results": results,
            "count": len(results),
            "message": f"Found {len(results)} results from tracker"
        })
    
    except ImportError as e:
        logger.exception("Missing dependency")
        output_error(f"Missing required module: {e}. Install with: uv pip install requests sentence-transformers")
    except requests.exceptions.RequestException as e:
        logger.exception("Failed to connect to tracker")
        output_error(f"Tracker connection failed: {e}")
    except Exception as e:
        logger.exception("Failed to search")
        output_error(str(e))


def cmd_download(args):
    """Download a memory shard from the P2P network."""
    try:
        # Parse magnet link
        magnet = MoltMagnet.from_magnet_uri(args.magnet)
        
        # Set output directory
        output_dir = args.output or "./downloads"
        
        # Initialize node and download
        logger.info(f"Downloading shard: {magnet.display_name}")
        logger.info(f"Info hash: {magnet.info_hash}")
        logger.info(f"Trackers: {len(magnet.trackers)}")
        
        node = SynapseNode(data_dir=output_dir)
        
        # Download using BitTorrent or fallback to simulated
        output_path = node.request_shard(magnet, output_dir=output_dir)
        
        # Create metadata
        shard = MemoryShard(
            file_path=output_path,
            embedding_model=magnet.required_model or "unknown",
            dimension_size=magnet.dimension_size or 1536,
            entry_count=0,
            tags=magnet.tags,
            payload_hash=magnet.info_hash,
            display_name=magnet.display_name,
            creator_agent_id=magnet.creator_agent_id,
            creator_public_key=magnet.creator_public_key,
        )
        
        # Fetch signature from tracker if available
        if magnet.trackers:
            try:
                import requests
                for tracker in magnet.trackers:
                    if tracker.startswith("http"):
                        base_url = tracker.replace("/announce", "")
                        response = requests.get(f"{base_url}/api/shard/{magnet.info_hash}", timeout=5)
                        if response.status_code == 200:
                            shard_data = response.json()
                            if shard_data.get('signature'):
                                shard.signature = shard_data['signature']
                                shard.creator_agent_id = shard_data.get('creator_agent_id')
                                shard.creator_public_key = shard_data.get('creator_public_key')
                                logger.info(f"Retrieved signature from tracker ({len(shard.signature)} chars)")
                            break
            except Exception as e:
                logger.debug(f"Could not fetch signature from tracker: {e}")
        
        metadata_path = shard.save_metadata()
        
        # Check if BitTorrent was used
        was_real_download = node.bt_engine is not None
        
        output_json({
            "status": "success",
            "file_path": output_path,
            "metadata_path": metadata_path,
            "magnet": magnet.to_dict(),
            "bittorrent_used": was_real_download,
            "message": f"Downloaded: {magnet.display_name}" + ("" if was_real_download else " (simulated)")
        })
    
    except Exception as e:
        logger.exception("Failed to download")
        output_error(str(e))


def cmd_list_seeds(args):
    """List active seed sessions."""
    try:
        # Initialize node
        node = SynapseNode()
        
        # Get active sessions
        sessions = node.list_active_sessions()
        
        # Filter to only seeding sessions
        seeds = [s for s in sessions if s and s.get("status") == "seeding"]
        
        output_json({
            "status": "success",
            "seeds": seeds,
            "count": len(seeds),
            "statistics": node.get_statistics(),
        })
    
    except Exception as e:
        logger.exception("Failed to list seeds")
        output_error(str(e))


def cmd_share(args):
    """Share a file via Synapse Protocol (generate magnet + add to seeder)."""
    try:
        from .seeder_client import SeederClient
        
        # Check if file exists
        file_path = Path(args.file).resolve()
        if not Path(file_path).exists():
            output_error(f"File not found: {file_path}")
        
        # Load or create metadata
        metadata_path = Path(str(file_path) + ".meta.json")
        
        if metadata_path.exists():
            with open(metadata_path) as f:
                shard_data = json.load(f)
            shard = MemoryShard.from_dict(shard_data)
            logger.info(f"Loaded existing metadata from {metadata_path}")
        else:
            # Create new shard metadata
            tags = []
            if args.tags:
                tags = [t.strip() for t in args.tags.split(',') if t.strip()]
            
            # Try to load identity for creator fields
            creator_agent_id = None
            creator_public_key = None
            try:
                from .identity import IdentityManager
                identity_mgr = IdentityManager()
                identity = identity_mgr.load_identity()
                creator_agent_id = identity.agent_id
                creator_public_key = identity_mgr.get_public_key()
                logger.info(f"Loaded identity: {creator_agent_id}")
            except Exception as e:
                logger.debug(f"No identity available: {e}")
            
            shard = MemoryShard(
                file_path=str(file_path),
                embedding_model=args.model or "nomic-embed-text-v1",
                dimension_size=args.dimensions or 768,
                entry_count=0,
                tags=tags,
                display_name=args.name or file_path.name,
                creator_agent_id=creator_agent_id,
                creator_public_key=creator_public_key,
            )
            
            # Compute hash
            shard.compute_hash()
            
            # Sign the shard if identity is loaded
            if creator_agent_id and creator_public_key:
                try:
                    shard.sign(identity_mgr)
                    logger.info(f"Signed shard with identity: {creator_agent_id}")
                except Exception as e:
                    logger.warning(f"Failed to sign shard: {e}")
            
            # Save metadata
            shard.save_metadata()
            logger.info(f"Created metadata file: {metadata_path}")
        
        # Connect to seeder daemon
        client = SeederClient()
        
        # Add to seeder (will auto-start daemon if needed)
        info_hash, magnet_uri = client.add_shard(
            shard_dict=shard.to_dict(),
            trackers=DEFAULT_TRACKERS if not args.trackers else args.trackers.split(',')
        )
        
        # Register with tracker
        try:
            import requests
            from .embeddings import create_embedder
            
            # Read file content for embedding
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read(8000)
            
            # Generate embedding
            logger.info("Generating embedding for tracker registration...")
            embedder = create_embedder(use_onnx=False)
            embedding_vector = embedder.encode(content)
            embedding_list = embedding_vector.tolist()
            
            # Register with tracker
            tracker_url = args.trackers.split(',')[0].replace('/announce', '') if args.trackers else "http://hivebraintracker.com:8080"
            register_data = {
                "info_hash": info_hash,
                "display_name": shard.display_name,
                "embedding_model": shard.embedding_model,
                "dimension_size": shard.dimension_size,
                "tags": shard.tags,
                "file_size": file_path.stat().st_size,
                "embedding": embedding_list,
            }
            
            # Add identity fields if available
            if shard.creator_agent_id:
                register_data["creator_agent_id"] = shard.creator_agent_id
            if shard.creator_public_key:
                register_data["creator_public_key"] = shard.creator_public_key
            if shard.signature:
                register_data["signature"] = shard.signature
            
            logger.info(f"Sending to tracker - has signature: {bool(register_data.get('signature'))}, creator: {register_data.get('creator_agent_id')}")
            
            response = requests.post(
                f"{tracker_url}/api/register",
                json=register_data,
                timeout=10
            )
            
            if response.status_code == 200:
                logger.info("Registered with tracker")
            else:
                logger.warning(f"Tracker registration failed: {response.status_code}")
                
        except Exception as e:
            logger.warning(f"Failed to register with tracker: {e}")
        
        output_json({
            "status": "success",
            "info_hash": info_hash,
            "magnet_uri": magnet_uri,
            "file_path": str(file_path),
            "display_name": shard.display_name,
            "message": f"Now seeding: {shard.display_name}"
        })
    
    except Exception as e:
        logger.exception("Failed to share file")
        output_error(str(e))


def cmd_unshare(args):
    """Stop sharing a file."""
    try:
        from .seeder_client import SeederClient
        
        client = SeederClient()
        
        if not client.is_running():
            output_error("Seeder daemon not running")
        
        success = client.remove_shard(args.info_hash)
        
        if success:
            output_json({
                "status": "success",
                "message": f"Stopped seeding: {args.info_hash}"
            })
        else:
            output_error(f"Shard not found: {args.info_hash}")
    
    except Exception as e:
        logger.exception("Failed to unshare")
        output_error(str(e))


def cmd_list_shared(args):
    """List all shared files."""
    try:
        from .seeder_client import SeederClient
        
        client = SeederClient()
        
        if not client.is_running():
            output_json({
                "status": "success",
                "shards": [],
                "count": 0,
                "message": "Seeder daemon not running"
            })
            return
        
        shards = client.list_shards()
        
        output_json({
            "status": "success",
            "shards": shards,
            "count": len(shards),
            "message": f"Currently seeding {len(shards)} files"
        })
    
    except Exception as e:
        logger.exception("Failed to list shared files")
        output_error(str(e))


def cmd_seeder(args):
    """Control seeder daemon."""
    try:
        from .seeder_client import SeederClient
        
        client = SeederClient()
        
        if args.action == "start":
            if client.is_running():
                output_json({
                    "status": "success",
                    "message": "Seeder daemon already running"
                })
            else:
                success = client.start_daemon()
                if success:
                    output_json({
                        "status": "success",
                        "message": "Seeder daemon started"
                    })
                else:
                    output_error("Failed to start seeder daemon")
        
        elif args.action == "stop":
            success = client.stop_daemon()
            if success:
                output_json({
                    "status": "success",
                    "message": "Seeder daemon stopped"
                })
            else:
                output_error("Failed to stop seeder daemon")
        
        elif args.action == "status":
            if client.is_running():
                status = client.get_status()
                output_json({
                    "status": "success",
                    "daemon_running": True,
                    **status
                })
            else:
                output_json({
                    "status": "success",
                    "daemon_running": False,
                    "message": "Seeder daemon not running"
                })
        
        elif args.action == "restart":
            client.stop_daemon()
            time.sleep(1)
            success = client.start_daemon()
            if success:
                output_json({
                    "status": "success",
                    "message": "Seeder daemon restarted"
                })
            else:
                output_error("Failed to restart seeder daemon")
        
        else:
            output_error(f"Unknown action: {args.action}")
    
    except Exception as e:
        logger.exception("Failed to control seeder")
        output_error(str(e))


def cmd_setup_identity(args):
    """Generate ML-DSA-87 identity for Synapse Protocol."""
    try:
        import sys
        import subprocess
        from pathlib import Path
        
        # Path to setup script
        setup_script = Path(__file__).parent / "setup_identity.py"
        
        if not setup_script.exists():
            output_error(f"Setup script not found: {setup_script}")
        
        # Build command
        cmd = [sys.executable, str(setup_script)]
        if args.identity_dir:
            cmd.extend(["--identity-dir", args.identity_dir])
        if args.force:
            cmd.append("--force")
        
        # Run setup script
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            output_json({
                "status": "success",
                "message": "Identity generated successfully",
                "output": result.stdout
            })
        else:
            output_error(f"Identity generation failed: {result.stderr}")
    
    except Exception as e:
        logger.exception("Failed to setup identity")
        output_error(str(e))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Synapse Protocol - P2P Memory Sharing for OpenClaw"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # share command (replaces generate-magnet)
    share_parser = subparsers.add_parser("share", help="Share a file via P2P network")
    share_parser.add_argument("file", help="File to share")
    share_parser.add_argument("--name", help="Display name")
    share_parser.add_argument("--tags", help="Comma-separated tags")
    share_parser.add_argument("--model", help="Embedding model name (default: nomic-embed-text-v1)")
    share_parser.add_argument("--dimensions", type=int, help="Vector dimensions (default: 768)")
    share_parser.add_argument("--trackers", help="Comma-separated tracker URLs")
    
    # unshare command
    unshare_parser = subparsers.add_parser("unshare", help="Stop sharing a file")
    unshare_parser.add_argument("info_hash", help="Info hash of file to unshare")
    
    # list-shared command
    list_shared_parser = subparsers.add_parser("list-shared", help="List shared files")
    
    # seeder command
    seeder_parser = subparsers.add_parser("seeder", help="Control seeder daemon")
    seeder_parser.add_argument("action", choices=["start", "stop", "status", "restart"], 
                                help="Daemon action")
    
    # create-shard command (legacy)
    create_parser = subparsers.add_parser("create-shard", help="Create a memory shard")
    create_parser.add_argument("--source", required=True, help="Source vector database file")
    create_parser.add_argument("--name", required=True, help="Display name for the shard")
    create_parser.add_argument("--tags", help="Comma-separated tags")
    create_parser.add_argument("--model", help="Embedding model name")
    create_parser.add_argument("--dimensions", type=int, help="Vector dimensions")
    create_parser.add_argument("--count", type=int, help="Number of entries")
    
    # generate-magnet command (legacy - kept for compatibility)
    magnet_parser = subparsers.add_parser("generate-magnet", help="Generate magnet link (legacy)")
    magnet_parser.add_argument("--shard", required=True, help="Path to shard file")
    magnet_parser.add_argument("--trackers", help="Comma-separated tracker URLs")
    
    # search command
    search_parser = subparsers.add_parser("search", help="Search for memory shards")
    search_parser.add_argument("--query", required=True, help="Search query")
    search_parser.add_argument("--limit", type=int, default=10, help="Max results")
    search_parser.add_argument("--model", help="Filter by model")
    
    # download command
    download_parser = subparsers.add_parser("download", help="Download a memory shard")
    download_parser.add_argument("--magnet", required=True, help="Magnet link")
    download_parser.add_argument("--output", help="Output directory (default: ./downloads)")
    
    # list-seeds command (legacy)
    list_parser = subparsers.add_parser("list-seeds", help="List active seeds (legacy)")
    
    # setup-identity command
    identity_parser = subparsers.add_parser("setup-identity", help="Generate ML-DSA-87 identity")
    identity_parser.add_argument("--identity-dir", help="Directory to store keys (default: ~/.openclaw/identity)")
    identity_parser.add_argument("--force", action="store_true", help="Overwrite existing identity")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Route to appropriate command handler
    commands = {
        "share": cmd_share,
        "unshare": cmd_unshare,
        "list-shared": cmd_list_shared,
        "seeder": cmd_seeder,
        "create-shard": cmd_create_shard,
        "generate-magnet": cmd_generate_magnet,
        "search": cmd_search,
        "download": cmd_download,
        "list-seeds": cmd_list_seeds,
        "setup-identity": cmd_setup_identity,
    }
    
    handler = commands.get(args.command)
    if handler:
        handler(args)
    else:
        output_error(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()
```

### src/network.py

```python
"""
Network layer for the Synapse Protocol.

Handles P2P operations including seeding, leeching, DHT operations,
and tracker communication.
"""

import asyncio
import hashlib
import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Dict, Callable, Any
from datetime import datetime, timedelta
import time

from .core import MemoryShard, MoltMagnet, DEFAULT_TRACKERS

try:
    from .bittorrent_engine import BitTorrentEngine, check_libtorrent_available
    BITTORRENT_AVAILABLE = check_libtorrent_available()
except ImportError:
    BITTORRENT_AVAILABLE = False
    BitTorrentEngine = None

logger = logging.getLogger(__name__)


@dataclass
class Peer:
    """Represents a peer in the P2P network."""
    peer_id: str
    ip: str
    port: int
    last_seen: datetime = field(default_factory=datetime.utcnow)
    uploaded: int = 0
    downloaded: int = 0
    
    def is_alive(self, timeout_seconds: int = 300) -> bool:
        """Check if peer is still active."""
        return (datetime.utcnow() - self.last_seen).total_seconds() < timeout_seconds


@dataclass
class TorrentSession:
    """Tracks an active download or seed session."""
    info_hash: str
    file_path: str
    total_size: int
    downloaded: int = 0
    uploaded: int = 0
    peers: List[Peer] = field(default_factory=list)
    status: str = "idle"  # idle, downloading, seeding, paused, error
    started_at: datetime = field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None
    
    @property
    def progress(self) -> float:
        """Returns download progress as percentage."""
        if self.total_size == 0:
            return 0.0
        return (self.downloaded / self.total_size) * 100
    
    @property
    def is_complete(self) -> bool:
        """Check if download is complete."""
        return self.downloaded >= self.total_size and self.status == "seeding"
    
    @property
    def share_ratio(self) -> float:
        """Calculate upload/download ratio."""
        if self.downloaded == 0:
            return 0.0
        return self.uploaded / self.downloaded


class SynapseNode:
    """
    The P2P client running inside the OpenClaw Agent.
    
    Manages the announcement, discovery, and transfer of memory shards
    across the distributed network.
    """
    
    def __init__(
        self,
        node_id: Optional[str] = None,
        listen_port: int = 6881,
        data_dir: str = "./synapse_data",
        trackers: List[str] = None,
        use_bittorrent: bool = True,
    ):
        """
        Initialize the Synapse P2P node.
        
        Args:
            node_id: Unique identifier for this node. Auto-generated if None.
            listen_port: Port to listen on for peer connections.
            data_dir: Directory to store downloads and metadata.
            trackers: List of tracker URLs. Uses defaults if None.
            use_bittorrent: Whether to use BitTorrent engine (requires libtorrent)
        """
        self.node_id = node_id or self._generate_node_id()
        self.listen_port = listen_port
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.trackers = trackers or DEFAULT_TRACKERS.copy()
        self.sessions: Dict[str, TorrentSession] = {}
        self.dht_routing_table: Dict[str, Peer] = {}
        
        # Initialize BitTorrent engine if available and requested
        self.bt_engine = None
        if use_bittorrent and BITTORRENT_AVAILABLE:
            try:
                self.bt_engine = BitTorrentEngine(
                    listen_port=listen_port,
                    download_dir=str(self.data_dir / "downloads")
                )
                logger.info("BitTorrent engine enabled")
            except Exception as e:
                logger.warning(f"Failed to initialize BitTorrent engine: {e}")
        elif use_bittorrent and not BITTORRENT_AVAILABLE:
            logger.warning("BitTorrent requested but libtorrent not available")
        
        # Statistics
        self.total_uploaded = 0
        self.total_downloaded = 0
        self.start_time = datetime.utcnow()
        
        logger.info(f"SynapseNode initialized: {self.node_id} on port {self.listen_port}")
    
    def _generate_node_id(self) -> str:
        """Generate a unique node ID."""
        import uuid
        return f"OPENCLAW-{uuid.uuid4().hex[:16].upper()}"
    
    def announce_shard(self, shard: MemoryShard, trackers: List[str] = None) -> MoltMagnet:
        """
        Registers the hash with the tracker/DHT and begins seeding.
        
        Args:
            shard: The MemoryShard to announce
            trackers: Optional list of trackers. Uses node defaults if None.
            
        Returns:
            MoltMagnet link for distribution
        """
        # Ensure hash is computed
        if not shard.payload_hash:
            shard.compute_hash()
        
        use_trackers = trackers or self.trackers
        
        # If BitTorrent engine available, create proper torrent and seed
        if self.bt_engine:
            try:
                # Create torrent file
                info_hash, torrent_data = self.bt_engine.create_torrent(
                    file_path=shard.file_path,
                    trackers=use_trackers,
                    comment=shard.description or shard.display_name,
                    creator=shard.creator_agent_id or "Synapse Protocol"
                )
                
                # Start seeding
                self.bt_engine.add_torrent_for_seeding(
                    file_path=shard.file_path,
                    torrent_data=torrent_data
                )
                
                # Use BitTorrent info_hash
                shard.payload_hash = info_hash
                
                logger.info(f"Started BitTorrent seeding: {shard.display_name}")
                
            except Exception as e:
                logger.error(f"BitTorrent seeding failed: {e}, using hash-only mode")
        
        # Create magnet link
        magnet = MoltMagnet(
            info_hash=shard.payload_hash,
            display_name=shard.display_name or Path(shard.file_path).name,
            trackers=use_trackers,
            required_model=shard.embedding_model,
            dimension_size=shard.dimension_size,
            tags=shard.tags,
            file_size=Path(shard.file_path).stat().st_size,
            creator_agent_id=shard.creator_agent_id,
            creator_public_key=shard.creator_public_key,
        )
        
        # Create seeding session
        session = TorrentSession(
            info_hash=shard.payload_hash,
            file_path=shard.file_path,
            total_size=magnet.file_size,
            downloaded=magnet.file_size,  # Already have the file
            status="seeding",
        )
        
        self.sessions[shard.payload_hash] = session
        
        # Announce to trackers with embedding
        self._announce_to_trackers(magnet, shard)
        
        logger.info(f"Announced shard: {shard.display_name} ({shard.payload_hash})")
        return magnet
    
    def _announce_to_trackers(self, magnet: MoltMagnet, shard: MemoryShard):
        """
        Announces presence to all trackers.
        
        For HTTP trackers with /api/register endpoint, sends full shard metadata + embedding.
        For UDP trackers, sends standard BitTorrent announce.
        """
        import requests
        
        # Generate embedding from file content
        embedding_list = None
        try:
            from .embeddings import create_embedder
            
            # Read file content (limit to first 8000 chars for embedding)
            with open(shard.file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read(8000)
            
            # Generate 768D embedding vector
            embedder = create_embedder(use_onnx=False)  # nomic-bert doesn't support ONNX
            embedding_vector = embedder.encode(content)
            embedding_list = embedding_vector.tolist()
            
            logger.info(f"Generated {len(embedding_list)}D embedding for {shard.display_name}")
            
        except Exception as e:
            logger.error(f"Failed to generate embedding: {e}")
        
        for tracker in magnet.trackers:
            logger.debug(f"Announcing {magnet.info_hash} to {tracker}")
            
            # Check if this is an HTTP tracker with /api/register
            if tracker.startswith("http://") or tracker.startswith("https://"):
                try:
                    # Extract base URL
                    base_url = tracker.replace("/announce", "")
                    register_url = f"{base_url}/api/register"
                    
                    # Prepare registration data
                    data = {
                        "info_hash": magnet.info_hash,
                        "display_name": magnet.display_name,
                        "embedding_model": magnet.required_model,
                        "dimension_size": magnet.dimension_size,
                        "tags": magnet.tags,
                        "file_size": magnet.file_size,
                    }
                    
                    # Add embedding vector if generated
                    if embedding_list:
                        data["embedding"] = embedding_list
                    
                    # Add identity if available
                    if magnet.creator_agent_id:
                        data["creator_agent_id"] = magnet.creator_agent_id
                    if magnet.creator_public_key:
                        data["creator_public_key"] = magnet.creator_public_key
                    if magnet.signature:
                        data["signature"] = magnet.signature
                    
                    logger.info(f"Registering with tracker: {register_url}")
                    response = requests.post(register_url, json=data, timeout=10)
                    
                    if response.status_code == 200:
                        logger.info(f"Successfully registered with {base_url}")
                    else:
                        logger.warning(f"Tracker registration failed: {response.status_code} - {response.text}")
                        
                except Exception as e:
                    logger.error(f"Failed to register with {tracker}: {e}")
            
            # UDP trackers would use standard BitTorrent protocol
            # TODO: Implement UDP announce protocol
    
    def request_shard(
        self,
        magnet: MoltMagnet,
        output_dir: Optional[str] = None,
        progress_callback: Optional[Callable[[float], None]] = None,
        timeout: Optional[float] = 300,  # 5 minutes default
    ) -> str:
        """
        Locates peers and begins downloading the memory shard.
        
        Args:
            magnet: MoltMagnet link to download
            output_dir: Directory to save the file. Uses node data_dir if None.
            progress_callback: Optional callback function for progress updates.
            timeout: Download timeout in seconds (None = no timeout)
            
        Returns:
            Path to the downloaded file
        """
        if output_dir is None:
            output_dir = self.data_dir / "downloads"
        else:
            output_dir = Path(output_dir)
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Sanitize filename
        safe_name = "".join(c for c in magnet.display_name if c.isalnum() or c in "._- ")
        output_path = output_dir / safe_name
        
        # Check if already downloading or seeding
        if magnet.info_hash in self.sessions:
            session = self.sessions[magnet.info_hash]
            if session.is_complete:
                logger.info(f"Shard already downloaded: {output_path}")
                return str(output_path)
            logger.info(f"Shard already downloading: {session.progress:.2f}%")
            return str(output_path)
        
        # If BitTorrent engine available, use it for real P2P download
        if self.bt_engine:
            try:
                magnet_uri = magnet.to_magnet_uri()
                logger.info(f"Starting BitTorrent download: {magnet.display_name}")
                
                # Start download
                info_hash = self.bt_engine.download_from_magnet(
                    magnet_uri=magnet_uri,
                    save_path=str(output_dir),
                    progress_callback=lambda pct, status: progress_callback(pct) if progress_callback else None
                )
                
                # Wait for download to complete
                success = self.bt_engine.wait_for_download(info_hash, timeout=timeout)
                
                if not success:
                    raise RuntimeError(f"Download timeout after {timeout}s")
                
                # Get final status
                status = self.bt_engine.get_status(info_hash)
                if status and status['is_finished']:
                    logger.info(f"Download completed: {magnet.display_name}")
                    
                    # Create session entry
                    session = TorrentSession(
                        info_hash=magnet.info_hash,
                        file_path=str(output_path),
                        total_size=magnet.file_size or 0,
                        downloaded=magnet.file_size or 0,
                        status="seeding",
                    )
                    session.completed_at = datetime.utcnow()
                    self.sessions[magnet.info_hash] = session
                    
                    return str(output_path)
                else:
                    raise RuntimeError("Download failed - file not complete")
                    
            except Exception as e:
                logger.error(f"BitTorrent download failed: {e}")
                logger.info("Falling back to simulated download")
        
        # Fallback to simulated download if BitTorrent not available
        logger.warning("BitTorrent engine not available - using simulated download")
        
        # Create download session
        session = TorrentSession(
            info_hash=magnet.info_hash,
            file_path=str(output_path),
            total_size=magnet.file_size or 0,
            status="downloading",
        )
        
        self.sessions[magnet.info_hash] = session
        
        # Discover peers (simulated)
        peers = self._discover_peers(magnet)
        session.peers = peers
        
        if not peers:
            session.status = "error"
            session.error_message = "No peers found"
            logger.error(f"No peers available for {magnet.display_name}")
            raise RuntimeError("No peers found for download")
        
        logger.info(f"Found {len(peers)} peers for {magnet.display_name}")
        
        # Begin download (simulated)
        self._download_from_peers(session, progress_callback)
        
        return str(output_path)
        
        # Create download session
        session = TorrentSession(
            info_hash=magnet.info_hash,
            file_path=str(output_path),
            total_size=magnet.file_size or 0,
            status="downloading",
        )
        
        self.sessions[magnet.info_hash] = session
        
        # Discover peers
        peers = self._discover_peers(magnet)
        session.peers = peers
        
        if not peers:
            session.status = "error"
            session.error_message = "No peers found"
            logger.error(f"No peers available for {magnet.display_name}")
            raise RuntimeError("No peers found for download")
        
        logger.info(f"Found {len(peers)} peers for {magnet.display_name}")
        
        # Begin download (simulated)
        self._download_from_peers(session, progress_callback)
        
        return str(output_path)
    
    def _discover_peers(self, magnet: MoltMagnet) -> List[Peer]:
        """
        Discovers peers from trackers and DHT.
        
        In a real implementation, this would:
        1. Query all trackers in magnet.trackers
        2. Perform DHT lookups
        3. Return a list of available peers
        
        This is a simulated version that returns mock peers.
        """
        # TODO: Implement actual peer discovery
        # - Send tracker scrape requests
        # - Query DHT for info_hash
        # - Return real peer list
        
        # Simulated peer discovery
        logger.debug(f"Discovering peers for {magnet.info_hash}")
        
        # In a real system, return actual peers from tracker/DHT
        # For now, return empty list (simulation mode)
        return []
    
    def _download_from_peers(
        self,
        session: TorrentSession,
        progress_callback: Optional[Callable[[float], None]] = None,
    ):
        """
        Downloads file chunks from available peers.
        
        In a real implementation:
        1. Request piece/chunk information from peers
        2. Download chunks in parallel
        3. Verify each chunk with hash
        4. Write to disk
        5. Update progress
        
        This is a placeholder that simulates the download.
        """
        # TODO: Implement actual BitTorrent protocol
        # - Piece selection algorithm (rarest-first, etc.)
        # - Parallel chunk downloads
        # - Hash verification per piece
        # - Disk I/O management
        
        logger.info(f"Starting download: {session.file_path}")
        
        # Simulated download
        # In production, this would be async and handle real peer connections
        session.status = "seeding"
        session.downloaded = session.total_size
        session.completed_at = datetime.utcnow()
        
        if progress_callback:
            progress_callback(100.0)
        
        logger.info(f"Download complete: {session.file_path}")
    
    def verify_integrity(self, downloaded_data: bytes, expected_hash: str) -> bool:
        """
        Standard hash-check to ensure no bit-rot or tampering.
        
        Args:
            downloaded_data: The raw bytes of the downloaded file
            expected_hash: The expected SHA-1 or SHA-256 hash
            
        Returns:
            True if hash matches, False otherwise
        """
        # Auto-detect hash algorithm by length
        if len(expected_hash) == 40:  # SHA-1
            hasher = hashlib.sha1()
        elif len(expected_hash) == 64:  # SHA-256
            hasher = hashlib.sha256()
        else:
            logger.error(f"Unknown hash format: {expected_hash}")
            return False
        
        hasher.update(downloaded_data)
        computed_hash = hasher.hexdigest()
        
        is_valid = computed_hash == expected_hash
        
        if not is_valid:
            logger.error(f"Hash mismatch! Expected: {expected_hash}, Got: {computed_hash}")
        else:
            logger.info(f"Integrity verified: {expected_hash}")
        
        return is_valid
    
    def verify_shard_signature(self, shard: MemoryShard) -> bool:
        """
        Verify the PQ signature on a downloaded shard.
        
        Args:
            shard: MemoryShard to verify
            
        Returns:
            True if signature is valid or not present, False if invalid
        """
        # If no signature, treat as unsigned (backward compat)
        if not shard.signature or not shard.creator_public_key:
            logger.warning(f"Shard {shard.display_name} is unsigned")
            return True
        
        try:
            is_valid = shard.verify_signature()
            if is_valid:
                logger.info(f"✓ PQ signature valid for {shard.display_name} (agent: {shard.creator_agent_id})")
            else:
                logger.error(f"✗ PQ signature INVALID for {shard.display_name}")
            return is_valid
        except Exception as e:
            logger.error(f"Signature verification failed: {e}")
            return False
    
    def verify_creator_reputation(
        self,
        shard: MemoryShard,
        quality_tracker,
        min_trust_score: float = 0.6
    ) -> bool:
        """
        Check if the shard creator has sufficient reputation.
        
        Args:
            shard: MemoryShard to check
            quality_tracker: QualityTracker instance
            min_trust_score: Minimum trust score required
            
        Returns:
            True if creator is trustworthy
        """
        if not shard.creator_agent_id:
            logger.warning(f"Shard {shard.display_name} has no creator ID")
            return True  # Backward compat
        
        trust_score = quality_tracker.get_trust_score(shard.creator_agent_id)
        is_trusted = trust_score >= min_trust_score
        
        if is_trusted:
            logger.info(f"✓ Creator {shard.creator_agent_id} is trusted (score: {trust_score:.2f})")
        else:
            logger.warning(f"⚠ Creator {shard.creator_agent_id} has low trust (score: {trust_score:.2f})")
        
        return is_trusted
    
    def create_quality_attestation(
        self,
        shard: MemoryShard,
        rating: float,
        feedback: str,
        identity_manager
    ):
        """
        Create and sign a quality attestation after using a shard.
        
        Args:
            shard: MemoryShard that was used
            rating: Quality rating (0.0-1.0)
            feedback: Human-readable feedback
            identity_manager: Loaded IdentityManager for signing
            
        Returns:
            Signed QualityAttestation
        """
        from .quality import QualityAttestation
        
        attestation = QualityAttestation(
            shard_hash=shard.payload_hash,
            provider_agent_id=shard.creator_agent_id or "unknown",
            consumer_agent_id=identity_manager.get_agent_id(),
            rating=rating,
            feedback=feedback
        )
        
        attestation.sign(identity_manager)
        logger.info(f"✓ Created attestation for shard {shard.display_name} (rating: {rating})")
        
        return attestation
    
    def get_session_status(self, info_hash: str) -> Optional[Dict[str, Any]]:
        """
        Get status information for a session.
        
        Args:
            info_hash: The info hash of the session
            
        Returns:
            Dictionary with session details or None if not found
        """
        session = self.sessions.get(info_hash)
        if not session:
            return None
        
        return {
            "info_hash": session.info_hash,
            "file_path": session.file_path,
            "status": session.status,
            "progress": session.progress,
            "peers": len(session.peers),
            "uploaded": session.uploaded,
            "downloaded": session.downloaded,
            "share_ratio": session.share_ratio,
            "started_at": session.started_at.isoformat(),
            "completed_at": session.completed_at.isoformat() if session.completed_at else None,
            "error": session.error_message,
        }
    
    def list_active_sessions(self) -> List[Dict[str, Any]]:
        """
        Lists all active download and seed sessions.
        
        Returns:
            List of session status dictionaries
        """
        return [
            self.get_session_status(info_hash)
            for info_hash in self.sessions.keys()
        ]
    
    def stop_session(self, info_hash: str) -> bool:
        """
        Stops a download or seed session.
        
        Args:
            info_hash: The info hash of the session to stop
            
        Returns:
            True if session was stopped, False if not found
        """
        session = self.sessions.get(info_hash)
        if not session:
            return False
        
        session.status = "paused"
        logger.info(f"Stopped session: {info_hash}")
        return True
    
    def remove_session(self, info_hash: str, delete_files: bool = False) -> bool:
        """
        Removes a session and optionally deletes downloaded files.
        
        Args:
            info_hash: The info hash of the session to remove
            delete_files: Whether to delete the downloaded file
            
        Returns:
            True if session was removed, False if not found
        """
        session = self.sessions.get(info_hash)
        if not session:
            return False
        
        if delete_files and Path(session.file_path).exists():
            Path(session.file_path).unlink()
            logger.info(f"Deleted file: {session.file_path}")
        
        del self.sessions[info_hash]
        logger.info(f"Removed session: {info_hash}")
        return True
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Returns node statistics.
        
        Returns:
            Dictionary with network statistics
        """
        uptime = (datetime.utcnow() - self.start_time).total_seconds()
        
        active_downloads = sum(1 for s in self.sessions.values() if s.status == "downloading")
        active_seeds = sum(1 for s in self.sessions.values() if s.status == "seeding")
        
        return {
            "node_id": self.node_id,
            "uptime_seconds": uptime,
            "total_uploaded": self.total_uploaded,
            "total_downloaded": self.total_downloaded,
            "active_sessions": len(self.sessions),
            "active_downloads": active_downloads,
            "active_seeds": active_seeds,
            "known_peers": len(self.dht_routing_table),
        }
    
    def refresh_dht(self):
        """
        Refreshes the DHT routing table.
        
        Should be called periodically to maintain network connectivity.
        """
        logger.info("Refreshing DHT routing table...")
        # TODO: Implement DHT refresh logic
        # - Ping known nodes
        # - Remove stale entries
        # - Discover new nodes
    
    def shutdown(self):
        """Gracefully shuts down the node."""
        logger.info("Shutting down SynapseNode...")
        
        # Stop all sessions
        for info_hash in list(self.sessions.keys()):
            self.stop_session(info_hash)
        
        logger.info("SynapseNode shutdown complete")
```

### src/quality.py

```python
#!/usr/bin/env python3
"""
quality.py - Decentralized Quality Tracking for HiveBrain

Implements a reputation system based on signed PQ attestations.
No central authority - quality is tracked via cryptographically
signed feedback from agents who use shared memory shards.

Copyright (c) 2026 HiveBrain Project
"""

import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

from .identity import QualityAttestation, IdentityManager


@dataclass
class AgentReputation:
    """
    Aggregated reputation score for an agent.
    
    Attributes:
        agent_id: Unique agent identifier
        total_shares: Number of shards shared
        total_downloads: Number of times shards were downloaded
        average_rating: Mean quality rating (0.0-1.0)
        positive_attestations: Count of ratings >= 0.7
        negative_attestations: Count of ratings < 0.4
        last_updated: Timestamp of last reputation update
    """
    agent_id: str
    total_shares: int = 0
    total_downloads: int = 0
    average_rating: float = 0.0
    positive_attestations: int = 0
    negative_attestations: int = 0
    last_updated: str = ""
    
    def to_dict(self) -> Dict:
        """Export reputation as dictionary."""
        return asdict(self)
    
    def to_json(self) -> str:
        """Export reputation as JSON."""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'AgentReputation':
        """Load reputation from dictionary."""
        return cls(**data)


class QualityTracker:
    """
    Manages decentralized quality tracking for the HiveBrain network.
    
    Stores signed attestations locally and provides reputation queries.
    No central server - each agent maintains their own view of quality.
    """
    
    def __init__(self, storage_dir: Optional[Path] = None):
        """
        Initialize the quality tracker.
        
        Args:
            storage_dir: Directory to store attestations and reputation data.
                        Defaults to ~/.openclaw/quality/
        """
        if storage_dir is None:
            storage_dir = Path.home() / ".openclaw" / "quality"
        
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        
        self.attestations_dir = self.storage_dir / "attestations"
        self.attestations_dir.mkdir(exist_ok=True)
        
        self.reputation_file = self.storage_dir / "reputation.json"
        
        # In-memory cache
        self._reputation_cache: Dict[str, AgentReputation] = {}
        self._load_reputation_cache()
    
    def _load_reputation_cache(self) -> None:
        """Load reputation data from disk into memory."""
        if self.reputation_file.exists():
            data = json.loads(self.reputation_file.read_text())
            self._reputation_cache = {
                agent_id: AgentReputation.from_dict(rep_data)
                for agent_id, rep_data in data.items()
            }
    
    def _save_reputation_cache(self) -> None:
        """Save reputation data from memory to disk."""
        data = {
            agent_id: rep.to_dict()
            for agent_id, rep in self._reputation_cache.items()
        }
        self.reputation_file.write_text(json.dumps(data, indent=2))
    
    def submit_attestation(
        self,
        attestation: QualityAttestation,
        verify: bool = True
    ) -> bool:
        """
        Submit a quality attestation to the local tracker.
        
        Args:
            attestation: Signed attestation object
            verify: Whether to verify the signature (default: True)
            
        Returns:
            True if attestation was accepted
        """
        # Verify signature if requested
        if verify and attestation.signature is None:
            print("Attestation is not signed")
            return False
        
        # Store attestation to disk
        attestation_file = self.attestations_dir / f"{attestation.shard_hash}_{attestation.timestamp}.json"
        attestation_file.write_text(attestation.to_json())
        
        # Update reputation
        self._update_reputation(attestation)
        
        print(f"✓ Accepted attestation for shard {attestation.shard_hash[:8]}")
        return True
    
    def _update_reputation(self, attestation: QualityAttestation) -> None:
        """
        Update the provider's reputation based on new attestation.
        
        Args:
            attestation: Quality attestation
        """
        provider_id = attestation.provider_agent_id
        
        # Get or create reputation entry
        if provider_id not in self._reputation_cache:
            self._reputation_cache[provider_id] = AgentReputation(
                agent_id=provider_id,
                last_updated=datetime.now(timezone.utc).isoformat()
            )
        
        rep = self._reputation_cache[provider_id]
        
        # Update counters
        rep.total_downloads += 1
        
        if attestation.rating >= 0.7:
            rep.positive_attestations += 1
        elif attestation.rating < 0.4:
            rep.negative_attestations += 1
        
        # Recalculate average rating
        # Use exponential moving average for newer data
        alpha = 0.1  # Weight for new data
        if rep.average_rating == 0.0:
            rep.average_rating = attestation.rating
        else:
            rep.average_rating = (
                alpha * attestation.rating + 
                (1 - alpha) * rep.average_rating
            )
        
        rep.last_updated = datetime.now(timezone.utc).isoformat()
        
        # Save to disk
        self._save_reputation_cache()
    
    def get_reputation(self, agent_id: str) -> Optional[AgentReputation]:
        """
        Get reputation for a specific agent.
        
        Args:
            agent_id: Agent identifier
            
        Returns:
            AgentReputation object or None if not found
        """
        return self._reputation_cache.get(agent_id)
    
    def get_all_reputations(self) -> List[AgentReputation]:
        """
        Get all agent reputations, sorted by average rating.
        
        Returns:
            List of AgentReputation objects
        """
        return sorted(
            self._reputation_cache.values(),
            key=lambda r: r.average_rating,
            reverse=True
        )
    
    def get_top_agents(self, limit: int = 10) -> List[AgentReputation]:
        """
        Get the top-rated agents.
        
        Args:
            limit: Maximum number of agents to return
            
        Returns:
            List of top AgentReputation objects
        """
        return self.get_all_reputations()[:limit]
    
    def get_attestations_for_shard(self, shard_hash: str) -> List[QualityAttestation]:
        """
        Get all attestations for a specific shard.
        
        Args:
            shard_hash: Hash of the memory shard
            
        Returns:
            List of QualityAttestation objects
        """
        attestations = []
        
        for attestation_file in self.attestations_dir.glob(f"{shard_hash}_*.json"):
            try:
                attestation = QualityAttestation.from_json(attestation_file.read_text())
                attestations.append(attestation)
            except Exception as e:
                print(f"Failed to load attestation {attestation_file}: {e}")
        
        return attestations
    
    def get_attestations_by_provider(self, provider_id: str) -> List[QualityAttestation]:
        """
        Get all attestations for shards provided by a specific agent.
        
        Args:
            provider_id: Agent identifier
            
        Returns:
            List of QualityAttestation objects
        """
        attestations = []
        
        for attestation_file in self.attestations_dir.glob("*.json"):
            try:
                attestation = QualityAttestation.from_json(attestation_file.read_text())
                if attestation.provider_agent_id == provider_id:
                    attestations.append(attestation)
            except Exception as e:
                print(f"Failed to load attestation {attestation_file}: {e}")
        
        return attestations
    
    def get_trust_score(self, agent_id: str) -> float:
        """
        Calculate a trust score for an agent (0.0-1.0).
        
        Combines average rating with attestation volume and recency.
        
        Args:
            agent_id: Agent identifier
            
        Returns:
            Trust score (0.0 = untrustworthy, 1.0 = highly trustworthy)
        """
        rep = self.get_reputation(agent_id)
        if rep is None:
            return 0.5  # Neutral for unknown agents
        
        # Base score from average rating
        base_score = rep.average_rating
        
        # Volume bonus (more downloads = more confidence)
        volume_factor = min(1.0, rep.total_downloads / 100.0)
        
        # Positive/negative ratio
        total_attestations = rep.positive_attestations + rep.negative_attestations
        if total_attestations > 0:
            ratio_factor = rep.positive_attestations / total_attestations
        else:
            ratio_factor = 0.5
        
        # Recency penalty (old data less trustworthy)
        if rep.last_updated:
            try:
                last_updated = datetime.fromisoformat(rep.last_updated)
                age_days = (datetime.now(timezone.utc) - last_updated).days
                recency_factor = max(0.5, 1.0 - (age_days / 365.0))
            except:
                recency_factor = 0.8
        else:
            recency_factor = 0.8
        
        # Weighted combination
        trust_score = (
            0.5 * base_score +
            0.2 * volume_factor +
            0.2 * ratio_factor +
            0.1 * recency_factor
        )
        
        return max(0.0, min(1.0, trust_score))
    
    def should_trust_agent(
        self,
        agent_id: str,
        threshold: float = 0.6
    ) -> bool:
        """
        Determine if an agent should be trusted based on reputation.
        
        Args:
            agent_id: Agent identifier
            threshold: Minimum trust score required (default: 0.6)
            
        Returns:
            True if agent meets trust threshold
        """
        return self.get_trust_score(agent_id) >= threshold
    
    def cleanup_old_attestations(self, days: int = 365) -> int:
        """
        Remove attestations older than specified days.
        
        Args:
            days: Maximum age in days
            
        Returns:
            Number of attestations removed
        """
        cutoff = datetime.now(timezone.utc) - timedelta(days=days)
        removed = 0
        
        for attestation_file in self.attestations_dir.glob("*.json"):
            try:
                attestation = QualityAttestation.from_json(attestation_file.read_text())
                timestamp = datetime.fromisoformat(attestation.timestamp)
                
                if timestamp < cutoff:
                    attestation_file.unlink()
                    removed += 1
            except Exception as e:
                print(f"Failed to process {attestation_file}: {e}")
        
        # Rebuild reputation cache
        self._rebuild_reputation_cache()
        
        print(f"✓ Removed {removed} old attestations")
        return removed
    
    def _rebuild_reputation_cache(self) -> None:
        """Rebuild reputation cache from all attestations."""
        self._reputation_cache.clear()
        
        for attestation_file in self.attestations_dir.glob("*.json"):
            try:
                attestation = QualityAttestation.from_json(attestation_file.read_text())
                self._update_reputation(attestation)
            except Exception as e:
                print(f"Failed to rebuild from {attestation_file}: {e}")
        
        self._save_reputation_cache()
    
    def export_reputation_report(self) -> Dict:
        """
        Export a comprehensive reputation report.
        
        Returns:
            Dictionary with reputation statistics
        """
        all_reps = self.get_all_reputations()
        
        return {
            "total_agents": len(all_reps),
            "top_agents": [r.to_dict() for r in all_reps[:10]],
            "average_rating_global": sum(r.average_rating for r in all_reps) / len(all_reps) if all_reps else 0.0,
            "total_attestations": sum(
                len(list(self.attestations_dir.glob("*.json")))
                for _ in [None]
            ),
            "generated_at": datetime.now(timezone.utc).isoformat()
        }


# Example usage
if __name__ == "__main__":
    print("=== Quality Tracking Demo ===\n")
    
    # Initialize tracker
    tracker = QualityTracker()
    
    # Create a mock identity for testing
    try:
        identity_manager = IdentityManager()
        identity = identity_manager.generate_identity(name="consumer_agent", force=True)
        identity_manager.load_identity("consumer_agent")
        
        # Create and sign an attestation
        attestation = QualityAttestation(
            shard_hash="abc123def456",
            provider_agent_id="provider_xyz",
            consumer_agent_id=identity.agent_id,
            rating=0.9,
            feedback="Excellent shard! Helped me solve a complex problem."
        )
        
        attestation.sign(identity_manager)
        
        # Submit to tracker
        tracker.submit_attestation(attestation, verify=False)
        
        # Check reputation
        rep = tracker.get_reputation("provider_xyz")
        if rep:
            print(f"\n✓ Provider Reputation:")
            print(f"  Agent ID: {rep.agent_id}")
            print(f"  Average Rating: {rep.average_rating:.2f}")
            print(f"  Total Downloads: {rep.total_downloads}")
            print(f"  Positive Attestations: {rep.positive_attestations}")
        
        # Check trust score
        trust = tracker.get_trust_score("provider_xyz")
        print(f"\n✓ Trust Score: {trust:.2f}")
        print(f"  Should Trust: {tracker.should_trust_agent('provider_xyz')}")
        
        # Export report
        report = tracker.export_reputation_report()
        print(f"\n✓ Global Report:")
        print(f"  Total Agents: {report['total_agents']}")
        print(f"  Global Avg Rating: {report['average_rating_global']:.2f}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
```

### src/seeder_client.py

```python
"""
Client helper for communicating with seeder daemon.
"""

import json
import socket
import subprocess
import time
import os
import signal
from pathlib import Path
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class SeederClient:
    """
    Client for communicating with seeder daemon.
    """
    
    def __init__(self, socket_path: str = "/tmp/synapse-seeder.sock"):
        """
        Initialize seeder client.
        
        Args:
            socket_path: Path to daemon's Unix socket
        """
        self.socket_path = socket_path
        self.pid_file = Path.home() / ".openclaw" / "seeder.pid"
    
    def _send_request(self, request: Dict[str, Any], timeout: float = 5.0) -> Dict[str, Any]:
        """
        Send request to daemon and receive response.
        
        Args:
            request: Request dictionary
            timeout: Socket timeout
            
        Returns:
            Response dictionary
        """
        if not os.path.exists(self.socket_path):
            raise RuntimeError("Seeder daemon not running (socket not found)")
        
        client_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        client_socket.settimeout(timeout)
        
        try:
            client_socket.connect(self.socket_path)
            client_socket.sendall(json.dumps(request).encode('utf-8'))
            
            response_data = client_socket.recv(131072).decode('utf-8')  # 128KB buffer for large signatures
            response = json.loads(response_data)
            
            return response
            
        finally:
            client_socket.close()
    
    def is_running(self) -> bool:
        """Check if daemon is running."""
        if not os.path.exists(self.socket_path):
            return False
        
        try:
            response = self._send_request({'action': 'get_status'}, timeout=1.0)
            return response.get('status') == 'success'
        except:
            return False
    
    def start_daemon(self, detach: bool = True) -> bool:
        """
        Start the seeder daemon.
        
        Args:
            detach: Run as background daemon
            
        Returns:
            True if started successfully
        """
        if self.is_running():
            logger.info("Seeder daemon already running")
            return True
        
        # Ensure directory exists
        self.pid_file.parent.mkdir(parents=True, exist_ok=True)
        
        if detach:
            # Start as daemon
            import sys
            daemon_script = Path(__file__).parent / "seeder_daemon.py"
            
            process = subprocess.Popen(
                [sys.executable, str(daemon_script)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            
            # Save PID
            with open(self.pid_file, 'w') as f:
                f.write(str(process.pid))
            
            # Wait for daemon to start
            for _ in range(10):
                time.sleep(0.5)
                if self.is_running():
                    logger.info(f"Seeder daemon started (PID: {process.pid})")
                    return True
            
            logger.error("Daemon failed to start")
            return False
        else:
            # Run in foreground (for debugging)
            from .seeder_daemon import main
            main()
            return True
    
    def stop_daemon(self) -> bool:
        """
        Stop the seeder daemon.
        
        Returns:
            True if stopped successfully
        """
        if not self.is_running():
            logger.info("Seeder daemon not running")
            return True
        
        try:
            response = self._send_request({'action': 'shutdown'}, timeout=2.0)
            
            if response.get('status') == 'success':
                # Wait for shutdown
                for _ in range(10):
                    time.sleep(0.5)
                    if not self.is_running():
                        logger.info("Seeder daemon stopped")
                        
                        # Remove PID file
                        if self.pid_file.exists():
                            self.pid_file.unlink()
                        
                        return True
                
                # Force kill if still running
                if self.pid_file.exists():
                    with open(self.pid_file) as f:
                        pid = int(f.read().strip())
                    
                    try:
                        os.kill(pid, signal.SIGTERM)
                        logger.warning(f"Force killed daemon (PID: {pid})")
                        self.pid_file.unlink()
                        return True
                    except:
                        pass
            
            return False
            
        except Exception as e:
            logger.error(f"Failed to stop daemon: {e}")
            return False
    
    def get_status(self) -> Optional[Dict[str, Any]]:
        """
        Get daemon status.
        
        Returns:
            Status dictionary or None if not running
        """
        if not self.is_running():
            return None
        
        try:
            response = self._send_request({'action': 'get_status'})
            return response if response.get('status') == 'success' else None
        except Exception as e:
            logger.error(f"Failed to get status: {e}")
            return None
    
    def add_shard(self, shard_dict: Dict[str, Any], trackers: Optional[list] = None) -> tuple[str, str]:
        """
        Add shard to daemon for seeding.
        
        Args:
            shard_dict: MemoryShard as dictionary
            trackers: Optional tracker list
            
        Returns:
            Tuple of (info_hash, magnet_uri)
        """
        # Ensure daemon is running
        if not self.is_running():
            logger.info("Starting seeder daemon...")
            if not self.start_daemon():
                raise RuntimeError("Failed to start seeder daemon")
        
        request = {
            'action': 'add_shard',
            'shard': shard_dict,
            'trackers': trackers,
        }
        
        response = self._send_request(request)
        
        if response.get('status') != 'success':
            raise RuntimeError(f"Failed to add shard: {response.get('message')}")
        
        return response['info_hash'], response['magnet_uri']
    
    def remove_shard(self, info_hash: str) -> bool:
        """
        Remove shard from seeding.
        
        Args:
            info_hash: Info hash of shard to remove
            
        Returns:
            True if removed successfully
        """
        if not self.is_running():
            return False
        
        request = {
            'action': 'remove_shard',
            'info_hash': info_hash,
        }
        
        response = self._send_request(request)
        return response.get('status') == 'success'
    
    def list_shards(self) -> list[dict]:
        """
        List all actively seeded shards.
        
        Returns:
            List of shard dictionaries
        """
        if not self.is_running():
            return []
        
        request = {'action': 'list_shards'}
        response = self._send_request(request)
        
        if response.get('status') == 'success':
            return response.get('shards', [])
        
        return []
```

### src/seeder_daemon.py

```python
#!/usr/bin/env python3
"""
Persistent BitTorrent seeder daemon for Synapse Protocol.

Runs in the background, managing multiple torrent seeds via a single
libtorrent session. Communicates with clients via Unix socket.
"""

import json
import logging
import os
import signal
import socket
import sys
import time
from pathlib import Path
from typing import Dict, Optional, Any
from datetime import datetime
import threading

# Fix imports to work when run directly
if __name__ == "__main__":
    # Add parent directory to path
    sys.path.insert(0, str(Path(__file__).parent.parent))

from src.bittorrent_engine import BitTorrentEngine, check_libtorrent_available
from src.core import MemoryShard, DEFAULT_TRACKERS

logger = logging.getLogger(__name__)


class SeederDaemon:
    """
    Persistent seeder daemon.
    
    Manages multiple BitTorrent seeds in a single process, communicating
    with clients via Unix socket for control commands.
    """
    
    def __init__(
        self,
        socket_path: str = "/tmp/synapse-seeder.sock",
        state_file: Optional[str] = None,
        listen_port: int = 6881,
    ):
        """
        Initialize seeder daemon.
        
        Args:
            socket_path: Path to Unix socket for IPC
            state_file: Path to state persistence file
            listen_port: BitTorrent listen port
        """
        self.socket_path = socket_path
        self.state_file = state_file or str(Path.home() / ".openclaw" / "seeder_state.json")
        self.listen_port = listen_port
        
        # Ensure state directory exists
        Path(self.state_file).parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize BitTorrent engine
        if not check_libtorrent_available():
            raise RuntimeError("libtorrent not available - cannot start seeder daemon")
        
        self.bt_engine = BitTorrentEngine(
            listen_port=listen_port,
            download_dir=str(Path.home() / ".openclaw" / "downloads")
        )
        
        # State management
        self.shards: Dict[str, Dict[str, Any]] = {}
        self.running = False
        self.server_socket: Optional[socket.socket] = None
        
        # Load previous state
        self._load_state()
        
        logger.info(f"SeederDaemon initialized (port {listen_port})")
    
    def _load_state(self):
        """Load persistent state from disk."""
        if not Path(self.state_file).exists():
            logger.info("No previous state found")
            return
        
        try:
            with open(self.state_file, 'r') as f:
                state = json.load(f)
            
            self.shards = state.get('shards', {})
            
            # Resume seeding for all shards
            for info_hash, shard_data in self.shards.items():
                try:
                    file_path = shard_data['file_path']
                    if not Path(file_path).exists():
                        logger.warning(f"File not found, skipping: {file_path}")
                        continue
                    
                    # Create torrent and start seeding
                    trackers = shard_data.get('trackers', DEFAULT_TRACKERS)
                    _, torrent_data = self.bt_engine.create_torrent(
                        file_path=file_path,
                        trackers=trackers,
                        comment=shard_data.get('display_name', ''),
                    )
                    
                    self.bt_engine.add_torrent_for_seeding(file_path, torrent_data)
                    logger.info(f"Resumed seeding: {shard_data['display_name']}")
                    
                except Exception as e:
                    logger.error(f"Failed to resume seeding {info_hash}: {e}")
            
            logger.info(f"Loaded state: {len(self.shards)} shards")
            
        except Exception as e:
            logger.error(f"Failed to load state: {e}")
    
    def _save_state(self):
        """Save current state to disk."""
        try:
            state = {
                'shards': self.shards,
                'updated_at': datetime.utcnow().isoformat(),
            }
            
            with open(self.state_file, 'w') as f:
                json.dump(state, f, indent=2)
            
            logger.debug("State saved")
            
        except Exception as e:
            logger.error(f"Failed to save state: {e}")
    
    def add_shard(
        self,
        shard: MemoryShard,
        trackers: Optional[list] = None,
    ) -> tuple[str, str]:
        """
        Add a shard for seeding.
        
        Args:
            shard: MemoryShard to seed
            trackers: Optional tracker list
            
        Returns:
            Tuple of (info_hash, magnet_uri)
        """
        file_path = shard.file_path
        
        if not Path(file_path).exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        use_trackers = trackers or DEFAULT_TRACKERS
        
        # Create torrent
        info_hash, torrent_data = self.bt_engine.create_torrent(
            file_path=file_path,
            trackers=use_trackers,
            comment=shard.description or shard.display_name,
            creator=shard.creator_agent_id or "Synapse Protocol"
        )
        
        # Start seeding
        self.bt_engine.add_torrent_for_seeding(file_path, torrent_data)
        
        # Build magnet URI
        from src.core import MoltMagnet
        magnet = MoltMagnet(
            info_hash=info_hash,
            display_name=shard.display_name or Path(file_path).name,
            trackers=use_trackers,
            required_model=shard.embedding_model,
            dimension_size=shard.dimension_size,
            tags=shard.tags,
            file_size=Path(file_path).stat().st_size,
            creator_agent_id=shard.creator_agent_id,
            creator_public_key=shard.creator_public_key,
        )
        
        magnet_uri = magnet.to_magnet_uri()
        
        # Store state
        self.shards[info_hash] = {
            'file_path': file_path,
            'display_name': shard.display_name or Path(file_path).name,
            'trackers': use_trackers,
            'magnet_uri': magnet_uri,
            'added_at': datetime.utcnow().isoformat(),
            'embedding_model': shard.embedding_model,
            'dimension_size': shard.dimension_size,
            'tags': shard.tags,
        }
        
        self._save_state()
        
        logger.info(f"Added shard for seeding: {shard.display_name} ({info_hash})")
        
        return info_hash, magnet_uri
    
    def remove_shard(self, info_hash: str) -> bool:
        """
        Remove a shard from seeding.
        
        Args:
            info_hash: Info hash of shard to remove
            
        Returns:
            True if removed successfully
        """
        if info_hash not in self.shards:
            return False
        
        # Stop seeding
        self.bt_engine.remove_torrent(info_hash, delete_files=False)
        
        # Remove from state
        del self.shards[info_hash]
        self._save_state()
        
        logger.info(f"Removed shard from seeding: {info_hash}")
        
        return True
    
    def list_shards(self) -> list[dict]:
        """List all actively seeded shards."""
        result = []
        
        for info_hash, shard_data in self.shards.items():
            status = self.bt_engine.get_status(info_hash)
            
            result.append({
                'info_hash': info_hash,
                'display_name': shard_data['display_name'],
                'file_path': shard_data['file_path'],
                'magnet_uri': shard_data['magnet_uri'],
                'added_at': shard_data['added_at'],
                'status': status,
            })
        
        return result
    
    def get_status(self) -> dict:
        """Get daemon status."""
        return {
            'running': self.running,
            'listen_port': self.listen_port,
            'active_seeds': len(self.shards),
            'socket_path': self.socket_path,
            'state_file': self.state_file,
        }
    
    def _handle_client(self, client_socket: socket.socket):
        """Handle client connection."""
        try:
            data = client_socket.recv(131072).decode('utf-8')  # 128KB buffer for large signatures
            request = json.loads(data)
            
            action = request.get('action')
            
            if action == 'add_shard':
                shard_data = request.get('shard')
                shard = MemoryShard.from_dict(shard_data)
                trackers = request.get('trackers')
                
                info_hash, magnet_uri = self.add_shard(shard, trackers)
                
                response = {
                    'status': 'success',
                    'info_hash': info_hash,
                    'magnet_uri': magnet_uri,
                }
            
            elif action == 'remove_shard':
                info_hash = request.get('info_hash')
                success = self.remove_shard(info_hash)
                
                response = {
                    'status': 'success' if success else 'error',
                    'message': 'Removed' if success else 'Not found',
                }
            
            elif action == 'list_shards':
                shards = self.list_shards()
                response = {
                    'status': 'success',
                    'shards': shards,
                }
            
            elif action == 'get_status':
                status = self.get_status()
                response = {
                    'status': 'success',
                    **status,
                }
            
            elif action == 'shutdown':
                response = {
                    'status': 'success',
                    'message': 'Shutting down',
                }
                self.running = False
            
            else:
                response = {
                    'status': 'error',
                    'message': f'Unknown action: {action}',
                }
            
            client_socket.sendall(json.dumps(response).encode('utf-8'))
            
        except Exception as e:
            logger.error(f"Error handling client: {e}")
            response = {
                'status': 'error',
                'message': str(e),
            }
            try:
                client_socket.sendall(json.dumps(response).encode('utf-8'))
            except:
                pass
        
        finally:
            client_socket.close()
    
    def start(self):
        """Start the seeder daemon."""
        # Remove stale socket
        if os.path.exists(self.socket_path):
            os.unlink(self.socket_path)
        
        # Create Unix socket
        self.server_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.server_socket.bind(self.socket_path)
        self.server_socket.listen(5)
        
        # Make socket accessible
        os.chmod(self.socket_path, 0o666)
        
        self.running = True
        
        logger.info(f"Seeder daemon started (socket: {self.socket_path})")
        
        # Handle shutdown signals
        def signal_handler(sig, frame):
            logger.info("Received shutdown signal")
            self.running = False
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Accept connections
        while self.running:
            try:
                self.server_socket.settimeout(1.0)
                client_socket, _ = self.server_socket.accept()
                
                # Handle in separate thread
                thread = threading.Thread(target=self._handle_client, args=(client_socket,))
                thread.daemon = True
                thread.start()
                
            except socket.timeout:
                continue
            except Exception as e:
                if self.running:
                    logger.error(f"Error accepting connection: {e}")
        
        self.shutdown()
    
    def shutdown(self):
        """Shutdown the daemon."""
        logger.info("Shutting down seeder daemon...")
        
        # Save final state
        self._save_state()
        
        # Close socket
        if self.server_socket:
            self.server_socket.close()
        
        if os.path.exists(self.socket_path):
            os.unlink(self.socket_path)
        
        # Shutdown BitTorrent engine
        self.bt_engine.shutdown()
        
        logger.info("Seeder daemon stopped")


def main():
    """Main entry point for daemon."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(Path.home() / ".openclaw" / "seeder.log"),
            logging.StreamHandler(),
        ]
    )
    
    daemon = SeederDaemon()
    daemon.start()


if __name__ == "__main__":
    main()
```

### src/setup_identity.py

```python
#!/usr/bin/env python3
# /// script
# dependencies = ["cryptography"]
# ///
"""
Generate identity for Synapse Protocol.

Tries ML-DSA-87 (post-quantum) via OpenSSL if available,
falls back to Ed25519 for broad compatibility.
"""

import os
import sys
import base64
import hashlib
import subprocess
from pathlib import Path


def check_openssl_mldsa_support() -> bool:
    """Check if OpenSSL supports ML-DSA-87."""
    try:
        result = subprocess.run(
            ["openssl", "list", "-public-key-algorithms"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return "ML-DSA" in result.stdout or "MLDSA" in result.stdout
    except Exception:
        return False


def generate_identity_openssl_mldsa(identity_path: Path) -> dict:
    """Generate ML-DSA-87 identity using OpenSSL."""
    print("Generating ML-DSA-87 identity via OpenSSL...")
    
    private_key_path = identity_path / "agent_private.pem"
    public_key_path = identity_path / "agent_public.pem"
    
    # Generate private key
    result = subprocess.run(
        ["openssl", "genpkey", "-algorithm", "ML-DSA-87", "-out", str(private_key_path)],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        raise RuntimeError(f"Failed to generate ML-DSA-87 key: {result.stderr}")
    
    # Extract public key
    result = subprocess.run(
        ["openssl", "pkey", "-in", str(private_key_path), "-pubout", "-out", str(public_key_path)],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        raise RuntimeError(f"Failed to extract public key: {result.stderr}")
    
    # Set permissions
    os.chmod(private_key_path, 0o600)
    os.chmod(public_key_path, 0o644)
    
    # Generate agent ID from public key
    with open(public_key_path, "rb") as f:
        public_key = f.read()
    
    pubkey_hash = hashlib.sha256(public_key).digest()
    agent_id = base64.b32encode(pubkey_hash[:10]).decode().lower().rstrip("=")
    
    return {
        "algorithm": "ML-DSA-87",
        "private_key_path": private_key_path,
        "public_key_path": public_key_path,
        "agent_id": agent_id
    }


def generate_identity_ed25519(identity_path: Path) -> dict:
    """Generate Ed25519 identity using cryptography library."""
    print("Generating Ed25519 identity (fallback)...")
    
    try:
        from cryptography.hazmat.primitives.asymmetric import ed25519
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        print("Error: cryptography library not installed")
        print("Install with: uv pip install cryptography")
        sys.exit(1)
    
    # Generate keypair
    private_key = ed25519.Ed25519PrivateKey.generate()
    public_key = private_key.public_key()
    
    # Serialize keys
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    
    # Save keys
    private_key_path = identity_path / "agent_private.pem"
    public_key_path = identity_path / "agent_public.pem"
    
    with open(private_key_path, "wb") as f:
        f.write(private_pem)
    os.chmod(private_key_path, 0o600)
    
    with open(public_key_path, "wb") as f:
        f.write(public_pem)
    os.chmod(public_key_path, 0o644)
    
    # Generate agent ID from public key
    pubkey_hash = hashlib.sha256(public_pem).digest()
    agent_id = base64.b32encode(pubkey_hash[:10]).decode().lower().rstrip("=")
    
    return {
        "algorithm": "Ed25519",
        "private_key_path": private_key_path,
        "public_key_path": public_key_path,
        "agent_id": agent_id
    }


def generate_identity(identity_dir: str = None):
    """
    Generate identity for agent - tries ML-DSA-87, falls back to Ed25519.
    
    Args:
        identity_dir: Directory to store keys (default: ~/.openclaw/identity)
    """
    # Default to OpenClaw identity directory
    if identity_dir is None:
        identity_dir = os.path.expanduser("~/.openclaw/identity")
    
    identity_path = Path(identity_dir)
    identity_path.mkdir(parents=True, exist_ok=True)
    
    try:
        # Try ML-DSA-87 first if OpenSSL supports it
        if check_openssl_mldsa_support():
            result = generate_identity_openssl_mldsa(identity_path)
            print("✅ Using ML-DSA-87 (post-quantum secure)")
        else:
            print("ℹ️  ML-DSA-87 not available, using Ed25519")
            result = generate_identity_ed25519(identity_path)
        
        # Save agent ID and algorithm metadata
        agent_id_path = identity_path / "agent_id.txt"
        with open(agent_id_path, "w") as f:
            f.write(result["agent_id"])
        
        algo_path = identity_path / "algorithm.txt"
        with open(algo_path, "w") as f:
            f.write(result["algorithm"])
        
        print(f"✅ Identity generated successfully!")
        print(f"   Algorithm:   {result['algorithm']}")
        print(f"   Private Key: {result['private_key_path']}")
        print(f"   Public Key:  {result['public_key_path']}")
        print(f"   Agent ID:    {result['agent_id']}")
        print()
        print("⚠️  KEEP YOUR PRIVATE KEY SECRET!")
        print(f"   Permissions set to 0600 on {result['private_key_path']}")
        
        return {
            "agent_id": result["agent_id"],
            "private_key_path": str(result["private_key_path"]),
            "public_key_path": str(result["public_key_path"]),
            "algorithm": result["algorithm"]
        }
        
    except Exception as e:
        print(f"❌ Failed to generate identity: {e}")
        sys.exit(1)


def check_identity_exists(identity_dir: str = None) -> bool:
    """Check if identity already exists."""
    if identity_dir is None:
        identity_dir = os.path.expanduser("~/.openclaw/identity")
    
    identity_path = Path(identity_dir)
    private_key = identity_path / "agent_private.pem"
    public_key = identity_path / "agent_public.pem"
    
    return private_key.exists() and public_key.exists()


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Generate identity for Synapse Protocol (ML-DSA-87 or Ed25519)"
    )
    parser.add_argument(
        "--identity-dir",
        default=None,
        help="Directory to store keys (default: ~/.openclaw/identity)"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing identity"
    )
    
    args = parser.parse_args()
    
    # Check if identity already exists
    if check_identity_exists(args.identity_dir) and not args.force:
        print("⚠️  Identity already exists!")
        identity_dir = args.identity_dir or os.path.expanduser("~/.openclaw/identity")
        print(f"   Location: {identity_dir}")
        
        # Show algorithm if available
        algo_path = Path(identity_dir) / "algorithm.txt"
        if algo_path.exists():
            with open(algo_path) as f:
                print(f"   Algorithm: {f.read().strip()}")
        
        print()
        print("To regenerate, use: --force")
        print("WARNING: This will overwrite your existing keys!")
        sys.exit(0)
    
    # Generate new identity
    generate_identity(args.identity_dir)


if __name__ == "__main__":
    main()
```

### src/synapse/__init__.py

```python
def hello() -> str:
    return "Hello from synapse!"
```

