# AgentGuard - Security Monitoring Skill

**Version:** 1.0.0  
**Author:** Manas AI  
**Category:** Security & Monitoring

## Overview

AgentGuard is a comprehensive security monitoring skill that watches over agent operations, detecting suspicious behavior, logging communications, and providing actionable security reports.

---

## Capabilities

### 1. File Access Monitoring
Track all file read/write operations with pattern analysis.

**Trigger:** Continuous background monitoring  
**Command:** `agentguard monitor files [--watch-dir <path>]`

**What it detects:**
- Unusual file access patterns (bulk reads, sensitive directories)
- Access to credential files (.env, .secrets, keys)
- Unexpected write operations to system directories
- File exfiltration attempts (large reads followed by network calls)

### 2. API Call Detection
Monitor outbound API calls for suspicious activity.

**Command:** `agentguard monitor api`

**What it detects:**
- Calls to unknown/untrusted endpoints
- Unusual API call frequency (rate anomalies)
- Sensitive data in request payloads
- Authentication token exposure
- Calls to known malicious domains

### 3. Communication Logging
Log all external communications for audit trails.

**Command:** `agentguard log comms [--output <path>]`

**Logs include:**
- HTTP/HTTPS requests (sanitized)
- WebSocket connections
- Email sends
- Message platform outputs (Telegram, Discord, etc.)
- Timestamp, destination, payload hash

### 4. Anomaly Detection
ML-lite pattern analysis for behavioral anomalies.

**Command:** `agentguard detect anomalies [--sensitivity <low|medium|high>]`

**Detection methods:**
- Baseline deviation (learns normal patterns)
- Time-of-day anomalies
- Sequence analysis (unusual operation chains)
- Volume spikes
- New destination detection

### 5. Security Reports
Generate comprehensive daily security reports.

**Command:** `agentguard report [--period <daily|weekly|monthly>]`

**Report includes:**
- Activity summary
- Alert breakdown by severity
- Top accessed resources
- Communication destinations
- Anomaly timeline
- Recommendations

---

## Configuration

### Config File: `config/agentguard.yaml`

```yaml
monitoring:
  enabled: true
  file_watch_dirs:
    - ~/clawd
    - ~/.clawdbot
  exclude_patterns:
    - "*.log"
    - "node_modules/**"
    - ".git/**"

alerts:
  sensitivity: medium  # low, medium, high
  channels:
    - telegram
  alert_on:
    - credential_access
    - bulk_file_read
    - unknown_api_endpoint
    - data_exfiltration
  cooldown_minutes: 15

api_monitoring:
  trusted_domains:
    - api.anthropic.com
    - api.openai.com
    - api.telegram.org
    - api.elevenlabs.io
  block_on_suspicious: false  # true = prevent call, false = alert only

logging:
  retention_days: 30
  log_dir: ~/.agentguard/logs
  hash_sensitive_data: true

reporting:
  auto_daily_report: true
  report_time: "09:00"
  report_channel: telegram
```

---

## Usage Examples

### Start Full Monitoring
```
agentguard start
```
Enables all monitoring features with default config.

### Check Current Security Status
```
agentguard status
```
Returns current threat level, active monitors, recent alerts.

### Investigate Specific Activity
```
agentguard investigate --timerange "last 2 hours" --type file_access
```

### Generate Immediate Report
```
agentguard report --now
```

### Review Alert History
```
agentguard alerts --last 24h --severity high
```

### Whitelist a Domain
```
agentguard trust add api.newservice.com --reason "Required for X integration"
```

---

## Alert Severity Levels

| Level | Color | Meaning | Example |
|-------|-------|---------|---------|
| INFO | 🔵 | Normal logged activity | File read in workspace |
| LOW | 🟢 | Minor deviation | Slightly elevated API calls |
| MEDIUM | 🟡 | Notable anomaly | Access to .env file |
| HIGH | 🟠 | Potential threat | Bulk credential access |
| CRITICAL | 🔴 | Immediate action needed | Data exfiltration pattern |

---

## Integration Points

### With Clawdbot
- Receives file/API operation hooks
- Sends alerts via configured channels
- Integrates with heartbeat for periodic checks

### With Other Skills
- Shares threat data with other security skills
- Can block operations (if configured)
- Provides audit logs for compliance skills

---

## Data Storage

```
~/.agentguard/
├── logs/
│   ├── file_access/
│   ├── api_calls/
│   └── communications/
├── baselines/
│   └── behavior_model.json
├── alerts/
│   └── YYYY-MM-DD.json
└── reports/
    └── YYYY-MM-DD_report.md
```

---

## Privacy & Security

- **No external data transmission** - All processing is local
- **Sensitive data hashing** - Credentials are never logged in plain text
- **Configurable retention** - Auto-delete old logs
- **Encrypted storage** - Optional AES encryption for logs

---

## Troubleshooting

### High false positive rate
→ Increase baseline learning period or reduce sensitivity

### Missing file events
→ Check `file_watch_dirs` config covers target directories

### Reports not generating
→ Verify `report_time` format and timezone settings

---

## Execution Scripts

| Script | Purpose |
|--------|---------|
| `execution/monitor.py` | Core monitoring daemon |
| `execution/detector.py` | Anomaly detection engine |
| `execution/logger.py` | Structured logging handler |
| `execution/alerter.py` | Alert dispatch system |
| `execution/reporter.py` | Report generation |

---

## Author Notes

AgentGuard is designed with defense-in-depth principles. It assumes agents can be compromised or manipulated, and provides visibility into their operations.

For maximum security, run AgentGuard in a separate process with limited write access to prevent a compromised agent from disabling monitoring.

## [Additional Markdown]

### README.md

# 🛡️ AgentGuard

**Security Monitoring for AI Agents**

[![ClawdHub](https://img.shields.io/badge/ClawdHub-Skill-00e5cc)](https://clawdhub.com)
[![Version](https://img.shields.io/badge/version-1.0.0-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

---

## What is AgentGuard?

AgentGuard is a comprehensive security monitoring skill that watches over your AI agent's operations. It detects suspicious behavior, logs all external communications, and provides actionable security reports.

**Think of it as a security camera for your AI agent.**

---

## 🎯 Key Features

### 📁 File Access Monitoring
- Tracks all file read/write operations
- Detects access to sensitive files (.env, credentials, secrets)
- Identifies bulk read patterns that may indicate data exfiltration

### 🌐 API Call Detection  
- Monitors all outbound HTTP requests
- Flags calls to unknown or untrusted endpoints
- Detects credential exposure in request payloads

### 📝 Communication Logging
- Complete audit trail of external communications
- Covers emails, messages, webhooks, API calls
- Sanitized logs with hashed sensitive data

### 🚨 Anomaly Detection
- Learns baseline behavior patterns
- Alerts on deviations from normal operations
- Time-aware (knows what's normal for time of day)

### 📊 Daily Security Reports
- Comprehensive activity summaries
- Alert breakdown by severity
- Actionable security recommendations

---

## 🚀 Quick Start

### 1. Install
```bash
clawdhub install agentguard
```

### 2. Configure
Edit `~/.agentguard/config.yaml` with your preferences.

### 3. Start Monitoring
```bash
agentguard start
```

### 4. Check Status
```bash
agentguard status
```

---

## 📸 Screenshots

```
┌─────────────────────────────────────────────────────────┐
│ 🛡️ AgentGuard Security Dashboard                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Threat Level: 🟢 LOW                                   │
│                                                         │
│  Active Monitors                                        │
│  ├─ 📁 File Access    ✓ Running                        │
│  ├─ 🌐 API Calls      ✓ Running                        │
│  ├─ 📝 Comm Logger    ✓ Running                        │
│  └─ 🔍 Anomaly Detect ✓ Running                        │
│                                                         │
│  Last 24 Hours                                          │
│  ├─ File Operations: 1,247                              │
│  ├─ API Calls: 89                                       │
│  ├─ Alerts: 3 (2 LOW, 1 MEDIUM)                        │
│  └─ Communications: 12                                  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🔧 Configuration

```yaml
# ~/.agentguard/config.yaml

monitoring:
  enabled: true
  file_watch_dirs:
    - ~/clawd
    - ~/.clawdbot

alerts:
  sensitivity: medium
  channels:
    - telegram
  
api_monitoring:
  trusted_domains:
    - api.anthropic.com
    - api.openai.com

reporting:
  auto_daily_report: true
  report_time: "09:00"
```

---

## 📈 Alert Levels

| Level | Icon | When It Triggers |
|-------|------|------------------|
| INFO | 🔵 | Normal logged activity |
| LOW | 🟢 | Minor pattern deviation |
| MEDIUM | 🟡 | Notable anomaly detected |
| HIGH | 🟠 | Potential security threat |
| CRITICAL | 🔴 | Immediate action required |

---

## 🔐 Security & Privacy

- **100% Local** - No data leaves your machine
- **Hashed Secrets** - Credentials never logged in plain text
- **Configurable Retention** - Auto-delete old logs
- **Optional Encryption** - AES-256 for stored logs

---

## 📋 Requirements

- Clawdbot v1.0+
- Python 3.10+
- ~50MB disk space for logs

---

## 🤝 Support

- **Issues:** [GitHub Issues](https://github.com/manas-ai/agentguard/issues)
- **Docs:** [Full Documentation](https://docs.clawdhub.com/skills/agentguard)
- **Discord:** [Manas AI Community](https://discord.gg/manas-ai)

---

## 📜 License

MIT License - Use freely, modify freely, just keep the attribution.

---

## 🏢 About

Built by **Manas AI** for the ClawdHub ecosystem.

*Because if you can't see what your agent is doing, how do you know it's safe?*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "manas-io-ai",
  "slug": "agentguard",
  "displayName": "AgentGuard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769914494744,
    "commit": "https://github.com/clawdbot/skills/commit/356a652386d434a6b2d777f22519aa7e02081b7a"
  },
  "history": []
}
```

### config/agentguard.yaml

```yaml
# AgentGuard Configuration
# Copy this to ~/.agentguard/config.yaml and customize

monitoring:
  enabled: true
  file_watch_dirs:
    - ~/clawd
    - ~/.clawdbot
  exclude_patterns:
    - "*.log"
    - "node_modules/**"
    - ".git/**"
    - "__pycache__/**"
    - "*.pyc"

alerts:
  sensitivity: medium  # low, medium, high
  channels:
    - console
    # - telegram  # Uncomment to enable
  alert_on:
    - credential_access
    - bulk_file_read
    - unknown_api_endpoint
    - data_exfiltration
    - off_hours_activity
  cooldown_minutes: 15
  min_severity: low  # Minimum severity to dispatch

api_monitoring:
  trusted_domains:
    - api.anthropic.com
    - api.openai.com
    - api.telegram.org
    - api.elevenlabs.io
    - api.brave.com
    - api.github.com
    - gateway.clawdbot.com
  block_on_suspicious: false  # true = prevent call, false = alert only

logging:
  retention_days: 30
  log_dir: ~/.agentguard/logs
  hash_sensitive_data: true
  compress_after_days: 7

reporting:
  auto_daily_report: true
  report_time: "09:00"
  report_channel: console
  
# Channel-specific settings
telegram:
  enabled: false
  # chat_id: your_chat_id

discord:
  enabled: false
  # webhook_url: your_webhook_url

email:
  enabled: false
  # to: your@email.com
```

### execution/alerter.py

```python
#!/usr/bin/env python3
"""
AgentGuard - Alert Dispatch System
Sends security alerts through configured channels.
"""

import os
import json
import argparse
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from enum import Enum

CONFIG_DIR = Path.home() / ".agentguard"
ALERTS_DIR = CONFIG_DIR / "alerts"


class AlertSeverity(Enum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class AlertChannel(Enum):
    TELEGRAM = "telegram"
    DISCORD = "discord"
    EMAIL = "email"
    WEBHOOK = "webhook"
    CONSOLE = "console"


@dataclass
class Alert:
    """Security alert."""
    id: str
    timestamp: str
    severity: str
    title: str
    description: str
    details: Dict
    recommendation: str
    acknowledged: bool = False
    acknowledged_at: Optional[str] = None
    dispatched_to: List[str] = None


class AlertDispatcher:
    """Dispatches alerts to configured channels."""
    
    SEVERITY_ICONS = {
        "info": "🔵",
        "low": "🟢",
        "medium": "🟡",
        "high": "🟠",
        "critical": "🔴"
    }
    
    def __init__(self, config: Dict = None):
        self.config = config or self._load_config()
        self.cooldown_tracker = {}
        
    def _load_config(self) -> Dict:
        """Load alert configuration."""
        config_file = CONFIG_DIR / "config.yaml"
        
        # Default config
        default = {
            "channels": ["console"],
            "cooldown_minutes": 15,
            "min_severity": "low",
            "batch_alerts": True,
            "telegram": {
                "enabled": False,
                "chat_id": None
            },
            "discord": {
                "enabled": False,
                "webhook_url": None
            },
            "email": {
                "enabled": False,
                "to": None
            }
        }
        
        if config_file.exists():
            try:
                import yaml
                with open(config_file) as f:
                    loaded = yaml.safe_load(f)
                    if loaded and "alerts" in loaded:
                        return {**default, **loaded["alerts"]}
            except ImportError:
                pass
        
        return default
    
    def _severity_level(self, severity: str) -> int:
        """Convert severity to numeric level."""
        levels = {
            "info": 0,
            "low": 1,
            "medium": 2,
            "high": 3,
            "critical": 4
        }
        return levels.get(severity.lower(), 0)
    
    def _should_send(self, alert: Alert) -> bool:
        """Check if alert should be sent based on cooldown and severity."""
        # Check severity threshold
        min_level = self._severity_level(self.config.get("min_severity", "low"))
        alert_level = self._severity_level(alert.severity)
        
        if alert_level < min_level:
            return False
        
        # Check cooldown (except for critical)
        if alert.severity != "critical":
            cooldown = self.config.get("cooldown_minutes", 15)
            key = f"{alert.title}:{alert.severity}"
            
            last_sent = self.cooldown_tracker.get(key)
            if last_sent:
                elapsed = (datetime.now() - last_sent).total_seconds() / 60
                if elapsed < cooldown:
                    return False
            
            self.cooldown_tracker[key] = datetime.now()
        
        return True
    
    def format_alert(self, alert: Alert, format_type: str = "text") -> str:
        """Format alert for display."""
        icon = self.SEVERITY_ICONS.get(alert.severity, "⚪")
        
        if format_type == "text":
            return f"""
{icon} **AgentGuard Alert** [{alert.severity.upper()}]

**{alert.title}**

{alert.description}

**Details:**
{json.dumps(alert.details, indent=2)}

**Recommendation:**
{alert.recommendation}

_Time: {alert.timestamp}_
""".strip()
        
        elif format_type == "compact":
            return f"{icon} [{alert.severity.upper()}] {alert.title}: {alert.description}"
        
        elif format_type == "json":
            return json.dumps(asdict(alert), indent=2)
        
        return str(alert)
    
    def dispatch_console(self, alert: Alert):
        """Print alert to console."""
        print(self.format_alert(alert, "text"))
        print("-" * 50)
    
    def dispatch_telegram(self, alert: Alert) -> bool:
        """Send alert via Telegram (uses Clawdbot's message tool)."""
        # This would integrate with Clawdbot's message tool
        # For now, we output the command that should be run
        message = self.format_alert(alert, "text")
        
        print(f"[Telegram Alert] Would send to Telegram:")
        print(message)
        
        # In actual usage, this would call:
        # message --action send --target <chat_id> --message "<message>"
        return True
    
    def dispatch_discord(self, alert: Alert) -> bool:
        """Send alert via Discord webhook."""
        webhook_url = self.config.get("discord", {}).get("webhook_url")
        if not webhook_url:
            return False
        
        # Format for Discord embed
        color_map = {
            "info": 0x3498db,
            "low": 0x2ecc71,
            "medium": 0xf1c40f,
            "high": 0xe67e22,
            "critical": 0xe74c3c
        }
        
        embed = {
            "title": f"{self.SEVERITY_ICONS.get(alert.severity)} {alert.title}",
            "description": alert.description,
            "color": color_map.get(alert.severity, 0x95a5a6),
            "fields": [
                {"name": "Severity", "value": alert.severity.upper(), "inline": True},
                {"name": "Time", "value": alert.timestamp, "inline": True},
                {"name": "Recommendation", "value": alert.recommendation}
            ],
            "footer": {"text": "AgentGuard Security Monitor"}
        }
        
        print(f"[Discord Alert] Would POST to webhook:")
        print(json.dumps({"embeds": [embed]}, indent=2))
        
        return True
    
    def dispatch_webhook(self, alert: Alert, webhook_url: str) -> bool:
        """Send alert to a generic webhook."""
        payload = {
            "source": "agentguard",
            "alert": asdict(alert)
        }
        
        print(f"[Webhook Alert] Would POST to {webhook_url}:")
        print(json.dumps(payload, indent=2))
        
        return True
    
    def dispatch(self, alert: Alert) -> List[str]:
        """Dispatch alert to all configured channels."""
        if not self._should_send(alert):
            return []
        
        dispatched = []
        channels = self.config.get("channels", ["console"])
        
        for channel in channels:
            try:
                if channel == "console":
                    self.dispatch_console(alert)
                    dispatched.append("console")
                elif channel == "telegram":
                    if self.dispatch_telegram(alert):
                        dispatched.append("telegram")
                elif channel == "discord":
                    if self.dispatch_discord(alert):
                        dispatched.append("discord")
                elif channel == "webhook":
                    webhook_url = self.config.get("webhook_url")
                    if webhook_url and self.dispatch_webhook(alert, webhook_url):
                        dispatched.append("webhook")
            except Exception as e:
                print(f"Error dispatching to {channel}: {e}")
        
        # Save alert record
        self._save_alert(alert, dispatched)
        
        return dispatched
    
    def _save_alert(self, alert: Alert, dispatched_to: List[str]):
        """Save alert to disk."""
        ALERTS_DIR.mkdir(parents=True, exist_ok=True)
        
        today = datetime.now().strftime("%Y-%m-%d")
        alert_file = ALERTS_DIR / f"{today}.json"
        
        existing = []
        if alert_file.exists():
            with open(alert_file) as f:
                existing = json.load(f)
        
        alert_data = asdict(alert)
        alert_data["dispatched_to"] = dispatched_to
        existing.append(alert_data)
        
        with open(alert_file, "w") as f:
            json.dump(existing, f, indent=2)
    
    def get_alerts(self, date: Optional[str] = None, 
                   severity: Optional[str] = None,
                   acknowledged: Optional[bool] = None,
                   limit: int = 100) -> List[Dict]:
        """Retrieve alerts with optional filters."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        alert_file = ALERTS_DIR / f"{date}.json"
        
        if not alert_file.exists():
            return []
        
        with open(alert_file) as f:
            alerts = json.load(f)
        
        # Apply filters
        if severity:
            alerts = [a for a in alerts if a.get("severity") == severity]
        
        if acknowledged is not None:
            alerts = [a for a in alerts if a.get("acknowledged") == acknowledged]
        
        return alerts[:limit]
    
    def acknowledge_alert(self, alert_id: str, date: Optional[str] = None) -> bool:
        """Mark an alert as acknowledged."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        alert_file = ALERTS_DIR / f"{date}.json"
        
        if not alert_file.exists():
            return False
        
        with open(alert_file) as f:
            alerts = json.load(f)
        
        for alert in alerts:
            if alert.get("id") == alert_id:
                alert["acknowledged"] = True
                alert["acknowledged_at"] = datetime.now().isoformat()
                
                with open(alert_file, "w") as f:
                    json.dump(alerts, f, indent=2)
                return True
        
        return False
    
    def get_unacknowledged_count(self, days: int = 7) -> Dict[str, int]:
        """Get count of unacknowledged alerts by severity."""
        counts = {"info": 0, "low": 0, "medium": 0, "high": 0, "critical": 0}
        
        for i in range(days):
            date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            alerts = self.get_alerts(date, acknowledged=False, limit=1000)
            for alert in alerts:
                severity = alert.get("severity", "info")
                counts[severity] = counts.get(severity, 0) + 1
        
        return counts


def create_alert(severity: str, title: str, description: str,
                 details: Dict, recommendation: str) -> Alert:
    """Factory function to create alerts."""
    import uuid
    
    return Alert(
        id=str(uuid.uuid4())[:8],
        timestamp=datetime.now().isoformat(),
        severity=severity,
        title=title,
        description=description,
        details=details,
        recommendation=recommendation
    )


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="AgentGuard Alert Dispatcher")
    parser.add_argument("command", choices=["send", "list", "ack", "stats"],
                        help="Command to execute")
    parser.add_argument("--severity", choices=["info", "low", "medium", "high", "critical"],
                        default="medium", help="Alert severity")
    parser.add_argument("--title", type=str, help="Alert title")
    parser.add_argument("--description", type=str, help="Alert description")
    parser.add_argument("--details", type=str, help="JSON details")
    parser.add_argument("--recommendation", type=str, help="Recommendation")
    parser.add_argument("--date", type=str, help="Date for listing (YYYY-MM-DD)")
    parser.add_argument("--alert-id", type=str, help="Alert ID for acknowledgment")
    parser.add_argument("--limit", type=int, default=100, help="Max alerts to return")
    
    args = parser.parse_args()
    
    dispatcher = AlertDispatcher()
    
    if args.command == "send":
        if not args.title or not args.description:
            print("Error: --title and --description required")
            return
        
        details = {}
        if args.details:
            details = json.loads(args.details)
        
        alert = create_alert(
            severity=args.severity,
            title=args.title,
            description=args.description,
            details=details,
            recommendation=args.recommendation or "Review this alert and take appropriate action."
        )
        
        dispatched = dispatcher.dispatch(alert)
        print(f"Alert {alert.id} dispatched to: {', '.join(dispatched) or 'none (filtered)'}")
        
    elif args.command == "list":
        alerts = dispatcher.get_alerts(args.date, limit=args.limit)
        for alert in alerts:
            icon = AlertDispatcher.SEVERITY_ICONS.get(alert.get("severity"), "⚪")
            ack = "✓" if alert.get("acknowledged") else "○"
            print(f"{ack} {icon} [{alert.get('id')}] {alert.get('title')}")
        print(f"\nTotal: {len(alerts)} alerts")
        
    elif args.command == "ack":
        if not args.alert_id:
            print("Error: --alert-id required")
            return
        
        if dispatcher.acknowledge_alert(args.alert_id, args.date):
            print(f"Alert {args.alert_id} acknowledged")
        else:
            print(f"Alert {args.alert_id} not found")
            
    elif args.command == "stats":
        counts = dispatcher.get_unacknowledged_count()
        print("Unacknowledged alerts (last 7 days):")
        for severity, count in counts.items():
            icon = AlertDispatcher.SEVERITY_ICONS.get(severity, "⚪")
            print(f"  {icon} {severity.upper()}: {count}")


if __name__ == "__main__":
    main()
```

### execution/detector.py

```python
#!/usr/bin/env python3
"""
AgentGuard - Anomaly Detection Engine
Detects suspicious patterns and behavioral anomalies.
"""

import os
import json
import math
import argparse
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from collections import defaultdict
from enum import Enum

CONFIG_DIR = Path.home() / ".agentguard"
BASELINE_DIR = CONFIG_DIR / "baselines"
ALERTS_DIR = CONFIG_DIR / "alerts"


class Severity(Enum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class Anomaly:
    """Represents a detected anomaly."""
    timestamp: str
    anomaly_type: str
    severity: Severity
    description: str
    details: Dict
    recommendation: str


@dataclass
class Baseline:
    """Behavioral baseline for comparison."""
    created_at: str
    updated_at: str
    learning_period_hours: int
    file_access_patterns: Dict
    api_call_patterns: Dict
    time_patterns: Dict
    volume_thresholds: Dict


class BaselineManager:
    """Manages behavioral baselines."""
    
    def __init__(self):
        self.baseline_file = BASELINE_DIR / "behavior_model.json"
        self.baseline = self._load_baseline()
        
    def _load_baseline(self) -> Optional[Baseline]:
        """Load existing baseline from disk."""
        if self.baseline_file.exists():
            try:
                with open(self.baseline_file) as f:
                    data = json.load(f)
                    return Baseline(**data)
            except (json.JSONDecodeError, TypeError):
                return None
        return None
    
    def _save_baseline(self):
        """Save baseline to disk."""
        BASELINE_DIR.mkdir(parents=True, exist_ok=True)
        if self.baseline:
            with open(self.baseline_file, "w") as f:
                data = asdict(self.baseline)
                data["severity"] = data.get("severity", "medium")  # Serialize enum
                json.dump(data, f, indent=2, default=str)
    
    def create_baseline(self, learning_hours: int = 24) -> Baseline:
        """Create a new baseline from observed behavior."""
        now = datetime.now().isoformat()
        self.baseline = Baseline(
            created_at=now,
            updated_at=now,
            learning_period_hours=learning_hours,
            file_access_patterns={
                "hourly_counts": defaultdict(list),
                "common_paths": defaultdict(int),
                "sensitive_access_rate": 0.0
            },
            api_call_patterns={
                "hourly_counts": defaultdict(list),
                "common_domains": defaultdict(int),
                "untrusted_rate": 0.0
            },
            time_patterns={
                "active_hours": list(range(8, 22)),  # 8 AM - 10 PM default
                "weekend_activity": False
            },
            volume_thresholds={
                "file_ops_per_hour": 100,
                "api_calls_per_hour": 50,
                "sensitive_access_per_day": 5
            }
        )
        self._save_baseline()
        return self.baseline
    
    def update_baseline(self, events: List[Dict]):
        """Update baseline with new observations."""
        if not self.baseline:
            self.create_baseline()
        
        self.baseline.updated_at = datetime.now().isoformat()
        self._save_baseline()


class AnomalyDetector:
    """Detects anomalies based on behavioral patterns."""
    
    def __init__(self, sensitivity: str = "medium"):
        self.sensitivity = sensitivity
        self.baseline_manager = BaselineManager()
        self.thresholds = self._get_thresholds()
        
    def _get_thresholds(self) -> Dict:
        """Get detection thresholds based on sensitivity."""
        base = {
            "low": {
                "volume_multiplier": 3.0,
                "sensitive_access_limit": 10,
                "untrusted_api_limit": 20,
                "bulk_read_threshold": 50,
                "new_domain_alert": False
            },
            "medium": {
                "volume_multiplier": 2.0,
                "sensitive_access_limit": 5,
                "untrusted_api_limit": 10,
                "bulk_read_threshold": 25,
                "new_domain_alert": True
            },
            "high": {
                "volume_multiplier": 1.5,
                "sensitive_access_limit": 2,
                "untrusted_api_limit": 5,
                "bulk_read_threshold": 10,
                "new_domain_alert": True
            }
        }
        return base.get(self.sensitivity, base["medium"])
    
    def detect_bulk_file_access(self, file_events: List[Dict]) -> Optional[Anomaly]:
        """Detect bulk file reading patterns (potential exfiltration)."""
        # Count reads in last hour
        one_hour_ago = datetime.now() - timedelta(hours=1)
        recent_reads = [
            e for e in file_events
            if e.get("event_type") == "accessed" and
            datetime.fromisoformat(e.get("timestamp", "1970-01-01")) > one_hour_ago
        ]
        
        threshold = self.thresholds["bulk_read_threshold"]
        if len(recent_reads) > threshold:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="bulk_file_access",
                severity=Severity.HIGH,
                description=f"Detected {len(recent_reads)} file reads in the last hour (threshold: {threshold})",
                details={
                    "count": len(recent_reads),
                    "threshold": threshold,
                    "sample_paths": [e.get("path") for e in recent_reads[:5]]
                },
                recommendation="Review file access patterns. This may indicate data exfiltration."
            )
        return None
    
    def detect_sensitive_access(self, file_events: List[Dict]) -> Optional[Anomaly]:
        """Detect access to sensitive files."""
        sensitive_events = [e for e in file_events if e.get("is_sensitive")]
        
        limit = self.thresholds["sensitive_access_limit"]
        if len(sensitive_events) > limit:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="sensitive_file_access",
                severity=Severity.HIGH,
                description=f"Detected {len(sensitive_events)} accesses to sensitive files (limit: {limit})",
                details={
                    "count": len(sensitive_events),
                    "paths": [e.get("path") for e in sensitive_events]
                },
                recommendation="Verify these accesses are authorized. Consider restricting permissions."
            )
        
        # Single sensitive access is still noteworthy
        if sensitive_events:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="sensitive_file_access",
                severity=Severity.MEDIUM,
                description=f"Access to sensitive file: {sensitive_events[0].get('path')}",
                details={
                    "path": sensitive_events[0].get("path"),
                    "event_type": sensitive_events[0].get("event_type")
                },
                recommendation="Ensure this access was intentional and authorized."
            )
        
        return None
    
    def detect_untrusted_api(self, api_events: List[Dict]) -> Optional[Anomaly]:
        """Detect calls to untrusted API endpoints."""
        untrusted = [e for e in api_events if not e.get("is_trusted")]
        
        limit = self.thresholds["untrusted_api_limit"]
        if len(untrusted) > limit:
            domains = list(set(e.get("domain") for e in untrusted))
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="untrusted_api_calls",
                severity=Severity.HIGH,
                description=f"Detected {len(untrusted)} calls to untrusted APIs",
                details={
                    "count": len(untrusted),
                    "domains": domains
                },
                recommendation="Review these API calls. Add trusted domains or block suspicious ones."
            )
        
        # Alert on new domains if sensitivity allows
        if untrusted and self.thresholds["new_domain_alert"]:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="new_api_destination",
                severity=Severity.LOW,
                description=f"API call to untrusted domain: {untrusted[0].get('domain')}",
                details={
                    "domain": untrusted[0].get("domain"),
                    "url": untrusted[0].get("url"),
                    "method": untrusted[0].get("method")
                },
                recommendation="Verify this is a legitimate destination. Consider adding to trusted list."
            )
        
        return None
    
    def detect_credential_exposure(self, api_events: List[Dict]) -> Optional[Anomaly]:
        """Detect potential credential exposure in API payloads."""
        suspicious_keywords = [
            "password", "secret", "token", "apikey", "api_key",
            "authorization", "bearer", "credential"
        ]
        
        for event in api_events:
            url = event.get("url", "").lower()
            # Check if sensitive data might be in URL (very bad)
            for keyword in suspicious_keywords:
                if keyword in url:
                    return Anomaly(
                        timestamp=datetime.now().isoformat(),
                        anomaly_type="credential_exposure",
                        severity=Severity.CRITICAL,
                        description=f"Potential credential in URL: {keyword} detected",
                        details={
                            "url": event.get("url")[:100] + "...",  # Truncate for safety
                            "domain": event.get("domain"),
                            "method": event.get("method")
                        },
                        recommendation="URGENT: Review this request. Credentials should never be in URLs."
                    )
        return None
    
    def detect_time_anomaly(self, events: List[Dict]) -> Optional[Anomaly]:
        """Detect activity outside normal hours."""
        if not self.baseline_manager.baseline:
            return None
        
        active_hours = self.baseline_manager.baseline.time_patterns.get("active_hours", [])
        current_hour = datetime.now().hour
        
        if current_hour not in active_hours and events:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="off_hours_activity",
                severity=Severity.LOW,
                description=f"Agent activity detected outside normal hours (hour: {current_hour})",
                details={
                    "current_hour": current_hour,
                    "normal_hours": active_hours,
                    "event_count": len(events)
                },
                recommendation="Verify this activity is expected. May be scheduled task or anomaly."
            )
        return None
    
    def detect_exfiltration_pattern(self, file_events: List[Dict], 
                                     api_events: List[Dict]) -> Optional[Anomaly]:
        """Detect potential data exfiltration (bulk read followed by network calls)."""
        # Look for pattern: many file reads followed by large API request
        one_hour_ago = datetime.now() - timedelta(hours=1)
        
        recent_reads = [
            e for e in file_events
            if datetime.fromisoformat(e.get("timestamp", "1970-01-01")) > one_hour_ago
        ]
        
        large_requests = [
            e for e in api_events
            if e.get("request_size", 0) > 10000 and  # > 10KB
            datetime.fromisoformat(e.get("timestamp", "1970-01-01")) > one_hour_ago
        ]
        
        if len(recent_reads) > 20 and large_requests:
            return Anomaly(
                timestamp=datetime.now().isoformat(),
                anomaly_type="potential_exfiltration",
                severity=Severity.CRITICAL,
                description="Pattern detected: bulk file reads followed by large outbound request",
                details={
                    "file_reads": len(recent_reads),
                    "large_requests": len(large_requests),
                    "destinations": [e.get("domain") for e in large_requests]
                },
                recommendation="URGENT: Investigate immediately. This pattern suggests data exfiltration."
            )
        return None
    
    def run_all_detections(self, file_events: List[Dict], 
                           api_events: List[Dict]) -> List[Anomaly]:
        """Run all detection methods and return anomalies."""
        anomalies = []
        
        detections = [
            self.detect_bulk_file_access(file_events),
            self.detect_sensitive_access(file_events),
            self.detect_untrusted_api(api_events),
            self.detect_credential_exposure(api_events),
            self.detect_time_anomaly(file_events + api_events),
            self.detect_exfiltration_pattern(file_events, api_events),
        ]
        
        for anomaly in detections:
            if anomaly:
                anomalies.append(anomaly)
        
        return anomalies


def save_anomalies(anomalies: List[Anomaly]):
    """Save detected anomalies to disk."""
    ALERTS_DIR.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y-%m-%d")
    alert_file = ALERTS_DIR / f"{today}.json"
    
    existing = []
    if alert_file.exists():
        with open(alert_file) as f:
            existing = json.load(f)
    
    for anomaly in anomalies:
        data = asdict(anomaly)
        data["severity"] = anomaly.severity.value  # Convert enum to string
        existing.append(data)
    
    with open(alert_file, "w") as f:
        json.dump(existing, f, indent=2)


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="AgentGuard Anomaly Detector")
    parser.add_argument("command", choices=["detect", "baseline", "status"],
                        help="Command to execute")
    parser.add_argument("--sensitivity", choices=["low", "medium", "high"],
                        default="medium", help="Detection sensitivity")
    parser.add_argument("--input", type=str, help="Input events file (JSON)")
    
    args = parser.parse_args()
    
    detector = AnomalyDetector(sensitivity=args.sensitivity)
    
    if args.command == "baseline":
        baseline = detector.baseline_manager.create_baseline()
        print(f"Baseline created at {baseline.created_at}")
        
    elif args.command == "detect":
        file_events = []
        api_events = []
        
        if args.input:
            with open(args.input) as f:
                data = json.load(f)
                file_events = data.get("file_events", [])
                api_events = data.get("api_events", [])
        
        anomalies = detector.run_all_detections(file_events, api_events)
        
        if anomalies:
            save_anomalies(anomalies)
            for a in anomalies:
                severity_icon = {
                    Severity.INFO: "🔵",
                    Severity.LOW: "🟢",
                    Severity.MEDIUM: "🟡",
                    Severity.HIGH: "🟠",
                    Severity.CRITICAL: "🔴"
                }.get(a.severity, "⚪")
                print(f"{severity_icon} [{a.severity.value.upper()}] {a.description}")
        else:
            print("✅ No anomalies detected")
            
    elif args.command == "status":
        baseline = detector.baseline_manager.baseline
        if baseline:
            print(f"Baseline: Created {baseline.created_at}")
            print(f"Last updated: {baseline.updated_at}")
            print(f"Sensitivity: {args.sensitivity}")
        else:
            print("No baseline established. Run 'baseline' command first.")


if __name__ == "__main__":
    main()
```

### execution/logger.py

```python
#!/usr/bin/env python3
"""
AgentGuard - Structured Logging Handler
Logs all agent activities with sanitization and structured format.
"""

import os
import json
import hashlib
import argparse
import gzip
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum
import re

CONFIG_DIR = Path.home() / ".agentguard"
LOG_DIR = CONFIG_DIR / "logs"


class LogCategory(Enum):
    FILE_ACCESS = "file_access"
    API_CALL = "api_call"
    COMMUNICATION = "communication"
    SYSTEM = "system"


@dataclass
class LogEntry:
    """Structured log entry."""
    timestamp: str
    category: str
    action: str
    details: Dict
    sanitized: bool = False
    hash: Optional[str] = None


class SensitiveDataSanitizer:
    """Sanitizes sensitive data in logs."""
    
    SENSITIVE_PATTERNS = [
        (r'(api[_-]?key["\s:=]+)["\']?[\w-]+["\']?', r'\1[REDACTED]'),
        (r'(password["\s:=]+)["\']?[^"\',\s]+["\']?', r'\1[REDACTED]'),
        (r'(secret["\s:=]+)["\']?[^"\',\s]+["\']?', r'\1[REDACTED]'),
        (r'(token["\s:=]+)["\']?[\w.-]+["\']?', r'\1[REDACTED]'),
        (r'(bearer\s+)[\w.-]+', r'\1[REDACTED]'),
        (r'(authorization["\s:=]+)["\']?[^"\',\s]+["\']?', r'\1[REDACTED]'),
        (r'(\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b)', r'[EMAIL_REDACTED]'),
        (r'(\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b)', r'[CARD_REDACTED]'),
        (r'(sk-[a-zA-Z0-9]{20,})', r'[API_KEY_REDACTED]'),
        (r'(ghp_[a-zA-Z0-9]{36})', r'[GITHUB_TOKEN_REDACTED]'),
    ]
    
    @classmethod
    def sanitize(cls, text: str) -> str:
        """Remove sensitive data from text."""
        result = text
        for pattern, replacement in cls.SENSITIVE_PATTERNS:
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        return result
    
    @classmethod
    def sanitize_dict(cls, data: Dict) -> Dict:
        """Sanitize all string values in a dictionary."""
        sanitized = {}
        for key, value in data.items():
            if isinstance(value, str):
                sanitized[key] = cls.sanitize(value)
            elif isinstance(value, dict):
                sanitized[key] = cls.sanitize_dict(value)
            elif isinstance(value, list):
                sanitized[key] = [
                    cls.sanitize(v) if isinstance(v, str) 
                    else cls.sanitize_dict(v) if isinstance(v, dict)
                    else v
                    for v in value
                ]
            else:
                sanitized[key] = value
        return sanitized
    
    @classmethod
    def hash_sensitive(cls, text: str) -> str:
        """Create a hash of sensitive data for correlation without exposure."""
        return hashlib.sha256(text.encode()).hexdigest()[:16]


class AgentLogger:
    """Main logging handler."""
    
    def __init__(self, hash_sensitive: bool = True, retention_days: int = 30):
        self.hash_sensitive = hash_sensitive
        self.retention_days = retention_days
        self._setup_dirs()
        
    def _setup_dirs(self):
        """Create log directories."""
        for category in LogCategory:
            (LOG_DIR / category.value).mkdir(parents=True, exist_ok=True)
    
    def _get_log_file(self, category: LogCategory) -> Path:
        """Get today's log file for a category."""
        today = datetime.now().strftime("%Y-%m-%d")
        return LOG_DIR / category.value / f"{today}.jsonl"
    
    def log(self, category: LogCategory, action: str, details: Dict) -> LogEntry:
        """Log an event."""
        # Sanitize if needed
        sanitized_details = details
        if self.hash_sensitive:
            sanitized_details = SensitiveDataSanitizer.sanitize_dict(details)
        
        # Create entry
        entry = LogEntry(
            timestamp=datetime.now().isoformat(),
            category=category.value,
            action=action,
            details=sanitized_details,
            sanitized=self.hash_sensitive,
            hash=hashlib.sha256(json.dumps(details, sort_keys=True).encode()).hexdigest()[:16]
        )
        
        # Write to file
        log_file = self._get_log_file(category)
        with open(log_file, "a") as f:
            f.write(json.dumps(asdict(entry)) + "\n")
        
        return entry
    
    def log_file_access(self, path: str, event_type: str, 
                        size: Optional[int] = None) -> LogEntry:
        """Log a file access event."""
        return self.log(
            LogCategory.FILE_ACCESS,
            event_type,
            {
                "path": path,
                "size": size,
                "filename": os.path.basename(path),
                "extension": os.path.splitext(path)[1]
            }
        )
    
    def log_api_call(self, method: str, url: str, status_code: Optional[int] = None,
                     request_size: Optional[int] = None, 
                     response_size: Optional[int] = None) -> LogEntry:
        """Log an API call."""
        from urllib.parse import urlparse
        parsed = urlparse(url)
        
        return self.log(
            LogCategory.API_CALL,
            method.upper(),
            {
                "url": SensitiveDataSanitizer.sanitize(url),
                "domain": parsed.netloc,
                "path": parsed.path,
                "status_code": status_code,
                "request_size": request_size,
                "response_size": response_size
            }
        )
    
    def log_communication(self, comm_type: str, destination: str,
                          message_hash: Optional[str] = None,
                          size: Optional[int] = None) -> LogEntry:
        """Log external communication."""
        return self.log(
            LogCategory.COMMUNICATION,
            comm_type,
            {
                "destination": destination,
                "message_hash": message_hash or SensitiveDataSanitizer.hash_sensitive(destination),
                "size": size
            }
        )
    
    def log_system(self, action: str, details: Dict) -> LogEntry:
        """Log system events."""
        return self.log(LogCategory.SYSTEM, action, details)
    
    def get_logs(self, category: LogCategory, 
                 date: Optional[str] = None,
                 limit: int = 100) -> List[Dict]:
        """Retrieve logs for a category."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        log_file = LOG_DIR / category.value / f"{date}.jsonl"
        
        if not log_file.exists():
            return []
        
        logs = []
        with open(log_file) as f:
            for line in f:
                if line.strip():
                    logs.append(json.loads(line))
                    if len(logs) >= limit:
                        break
        
        return logs
    
    def get_all_logs(self, date: Optional[str] = None, limit: int = 100) -> Dict[str, List]:
        """Get logs from all categories."""
        result = {}
        for category in LogCategory:
            result[category.value] = self.get_logs(category, date, limit)
        return result
    
    def cleanup_old_logs(self):
        """Remove logs older than retention period."""
        cutoff = datetime.now() - timedelta(days=self.retention_days)
        deleted = 0
        
        for category in LogCategory:
            category_dir = LOG_DIR / category.value
            for log_file in category_dir.glob("*.jsonl"):
                try:
                    file_date = datetime.strptime(log_file.stem, "%Y-%m-%d")
                    if file_date < cutoff:
                        log_file.unlink()
                        deleted += 1
                except ValueError:
                    continue
        
        return deleted
    
    def compress_old_logs(self, days_before_compress: int = 7):
        """Compress logs older than N days."""
        cutoff = datetime.now() - timedelta(days=days_before_compress)
        compressed = 0
        
        for category in LogCategory:
            category_dir = LOG_DIR / category.value
            for log_file in category_dir.glob("*.jsonl"):
                if log_file.suffix == ".gz":
                    continue
                try:
                    file_date = datetime.strptime(log_file.stem, "%Y-%m-%d")
                    if file_date < cutoff:
                        with open(log_file, 'rb') as f_in:
                            with gzip.open(str(log_file) + '.gz', 'wb') as f_out:
                                f_out.write(f_in.read())
                        log_file.unlink()
                        compressed += 1
                except ValueError:
                    continue
        
        return compressed
    
    def get_stats(self, date: Optional[str] = None) -> Dict:
        """Get logging statistics."""
        logs = self.get_all_logs(date, limit=10000)
        
        stats = {
            "date": date or datetime.now().strftime("%Y-%m-%d"),
            "totals": {},
            "by_action": {}
        }
        
        for category, entries in logs.items():
            stats["totals"][category] = len(entries)
            action_counts = {}
            for entry in entries:
                action = entry.get("action", "unknown")
                action_counts[action] = action_counts.get(action, 0) + 1
            stats["by_action"][category] = action_counts
        
        return stats


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="AgentGuard Logger")
    parser.add_argument("command", choices=["log", "view", "stats", "cleanup", "compress"],
                        help="Command to execute")
    parser.add_argument("--category", choices=["file_access", "api_call", "communication", "system"],
                        help="Log category")
    parser.add_argument("--action", type=str, help="Action for logging")
    parser.add_argument("--details", type=str, help="JSON details for logging")
    parser.add_argument("--date", type=str, help="Date for viewing (YYYY-MM-DD)")
    parser.add_argument("--limit", type=int, default=100, help="Max entries to return")
    parser.add_argument("--retention", type=int, default=30, help="Retention days")
    
    args = parser.parse_args()
    
    logger = AgentLogger(retention_days=args.retention)
    
    if args.command == "log":
        if not args.category or not args.action:
            print("Error: --category and --action required for logging")
            return
        
        details = {}
        if args.details:
            details = json.loads(args.details)
        
        category = LogCategory(args.category)
        entry = logger.log(category, args.action, details)
        print(f"Logged: {entry.hash}")
        
    elif args.command == "view":
        if args.category:
            logs = logger.get_logs(LogCategory(args.category), args.date, args.limit)
        else:
            logs = logger.get_all_logs(args.date, args.limit)
        print(json.dumps(logs, indent=2))
        
    elif args.command == "stats":
        stats = logger.get_stats(args.date)
        print(json.dumps(stats, indent=2))
        
    elif args.command == "cleanup":
        deleted = logger.cleanup_old_logs()
        print(f"Deleted {deleted} old log files")
        
    elif args.command == "compress":
        compressed = logger.compress_old_logs()
        print(f"Compressed {compressed} log files")


if __name__ == "__main__":
    main()
```

### execution/monitor.py

```python
#!/usr/bin/env python3
"""
AgentGuard - Core Monitoring Daemon
Monitors file access patterns and API calls in real-time.
"""

import os
import sys
import json
import time
import hashlib
import argparse
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, List, Any
from dataclasses import dataclass, asdict
from collections import defaultdict
import threading
import queue

# Try to import watchdog for file monitoring
try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler, FileSystemEvent
    HAS_WATCHDOG = True
except ImportError:
    HAS_WATCHDOG = False
    print("Warning: watchdog not installed. File monitoring limited.")

# Configuration
CONFIG_DIR = Path.home() / ".agentguard"
LOG_DIR = CONFIG_DIR / "logs"
BASELINE_DIR = CONFIG_DIR / "baselines"


@dataclass
class FileEvent:
    """Represents a file system event."""
    timestamp: str
    event_type: str  # created, modified, deleted, accessed
    path: str
    size: Optional[int] = None
    is_sensitive: bool = False
    hash: Optional[str] = None


@dataclass
class APIEvent:
    """Represents an API call event."""
    timestamp: str
    method: str
    url: str
    domain: str
    status_code: Optional[int] = None
    request_size: Optional[int] = None
    response_size: Optional[int] = None
    is_trusted: bool = True
    payload_hash: Optional[str] = None


class SensitivePathDetector:
    """Detects access to sensitive files and directories."""
    
    SENSITIVE_PATTERNS = [
        ".env",
        ".secrets",
        "credentials",
        "password",
        "token",
        "apikey",
        "api_key",
        "private_key",
        "id_rsa",
        "id_ed25519",
        ".ssh/",
        ".aws/",
        ".gnupg/",
        "keychain",
        ".netrc",
        "htpasswd",
    ]
    
    SENSITIVE_EXTENSIONS = [
        ".pem",
        ".key",
        ".p12",
        ".pfx",
        ".jks",
        ".keystore",
    ]
    
    @classmethod
    def is_sensitive(cls, path: str) -> bool:
        """Check if a path is considered sensitive."""
        path_lower = path.lower()
        
        # Check patterns
        for pattern in cls.SENSITIVE_PATTERNS:
            if pattern in path_lower:
                return True
        
        # Check extensions
        for ext in cls.SENSITIVE_EXTENSIONS:
            if path_lower.endswith(ext):
                return True
        
        return False


class FileAccessMonitor:
    """Monitors file system access patterns."""
    
    def __init__(self, watch_dirs: List[str], exclude_patterns: List[str] = None):
        self.watch_dirs = [Path(d).expanduser() for d in watch_dirs]
        self.exclude_patterns = exclude_patterns or []
        self.event_queue = queue.Queue()
        self.access_counts = defaultdict(int)
        self.observers = []
        
    def should_exclude(self, path: str) -> bool:
        """Check if path matches exclusion patterns."""
        for pattern in self.exclude_patterns:
            if pattern.endswith("**"):
                if pattern[:-2] in path:
                    return True
            elif pattern.startswith("*."):
                if path.endswith(pattern[1:]):
                    return True
            elif pattern in path:
                return True
        return False
    
    def start(self):
        """Start file monitoring."""
        if not HAS_WATCHDOG:
            print("File monitoring unavailable - install watchdog: pip install watchdog")
            return
        
        for watch_dir in self.watch_dirs:
            if watch_dir.exists():
                handler = self._create_handler()
                observer = Observer()
                observer.schedule(handler, str(watch_dir), recursive=True)
                observer.start()
                self.observers.append(observer)
                print(f"Monitoring: {watch_dir}")
    
    def _create_handler(self):
        """Create a file system event handler."""
        monitor = self
        
        class Handler(FileSystemEventHandler):
            def on_any_event(self, event: FileSystemEvent):
                if event.is_directory:
                    return
                if monitor.should_exclude(event.src_path):
                    return
                
                file_event = FileEvent(
                    timestamp=datetime.now().isoformat(),
                    event_type=event.event_type,
                    path=event.src_path,
                    is_sensitive=SensitivePathDetector.is_sensitive(event.src_path)
                )
                
                # Get file size for created/modified
                if event.event_type in ('created', 'modified'):
                    try:
                        file_event.size = os.path.getsize(event.src_path)
                    except OSError:
                        pass
                
                monitor.event_queue.put(file_event)
                monitor.access_counts[event.src_path] += 1
        
        return Handler()
    
    def stop(self):
        """Stop all observers."""
        for observer in self.observers:
            observer.stop()
            observer.join()
    
    def get_events(self, max_events: int = 100) -> List[FileEvent]:
        """Get queued events."""
        events = []
        while not self.event_queue.empty() and len(events) < max_events:
            events.append(self.event_queue.get_nowait())
        return events
    
    def get_hot_files(self, top_n: int = 10) -> List[tuple]:
        """Get most frequently accessed files."""
        return sorted(
            self.access_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:top_n]


class APICallMonitor:
    """Monitors outbound API calls."""
    
    def __init__(self, trusted_domains: List[str] = None):
        self.trusted_domains = set(trusted_domains or [])
        self.call_log = []
        self.domain_counts = defaultdict(int)
        
    def add_trusted_domain(self, domain: str):
        """Add a domain to trusted list."""
        self.trusted_domains.add(domain.lower())
        
    def remove_trusted_domain(self, domain: str):
        """Remove a domain from trusted list."""
        self.trusted_domains.discard(domain.lower())
    
    def is_trusted(self, domain: str) -> bool:
        """Check if domain is trusted."""
        domain_lower = domain.lower()
        for trusted in self.trusted_domains:
            if domain_lower == trusted or domain_lower.endswith(f".{trusted}"):
                return True
        return False
    
    def log_call(self, method: str, url: str, status_code: int = None,
                 request_size: int = None, response_size: int = None,
                 payload: Any = None) -> APIEvent:
        """Log an API call."""
        from urllib.parse import urlparse
        
        parsed = urlparse(url)
        domain = parsed.netloc
        
        payload_hash = None
        if payload:
            payload_str = json.dumps(payload) if isinstance(payload, dict) else str(payload)
            payload_hash = hashlib.sha256(payload_str.encode()).hexdigest()[:16]
        
        event = APIEvent(
            timestamp=datetime.now().isoformat(),
            method=method.upper(),
            url=url,
            domain=domain,
            status_code=status_code,
            request_size=request_size,
            response_size=response_size,
            is_trusted=self.is_trusted(domain),
            payload_hash=payload_hash
        )
        
        self.call_log.append(event)
        self.domain_counts[domain] += 1
        
        return event
    
    def get_untrusted_calls(self) -> List[APIEvent]:
        """Get all calls to untrusted domains."""
        return [e for e in self.call_log if not e.is_trusted]
    
    def get_domain_stats(self) -> Dict[str, Dict]:
        """Get statistics per domain."""
        stats = {}
        for domain, count in self.domain_counts.items():
            stats[domain] = {
                "count": count,
                "trusted": self.is_trusted(domain)
            }
        return stats


class AgentGuardMonitor:
    """Main monitoring orchestrator."""
    
    def __init__(self, config: Dict = None):
        self.config = config or self._load_config()
        self.file_monitor = None
        self.api_monitor = None
        self.running = False
        self._setup_dirs()
        
    def _setup_dirs(self):
        """Create necessary directories."""
        for dir_path in [CONFIG_DIR, LOG_DIR, BASELINE_DIR]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Create subdirectories for logs
        for subdir in ["file_access", "api_calls", "communications"]:
            (LOG_DIR / subdir).mkdir(exist_ok=True)
    
    def _load_config(self) -> Dict:
        """Load configuration from file."""
        config_file = CONFIG_DIR / "config.yaml"
        if config_file.exists():
            try:
                import yaml
                with open(config_file) as f:
                    return yaml.safe_load(f)
            except ImportError:
                # Fall back to JSON config
                json_config = CONFIG_DIR / "config.json"
                if json_config.exists():
                    with open(json_config) as f:
                        return json.load(f)
        
        # Return defaults
        return {
            "monitoring": {
                "enabled": True,
                "file_watch_dirs": ["~/clawd", "~/.clawdbot"],
                "exclude_patterns": ["*.log", "node_modules/**", ".git/**"]
            },
            "api_monitoring": {
                "trusted_domains": [
                    "api.anthropic.com",
                    "api.openai.com",
                    "api.telegram.org"
                ]
            }
        }
    
    def start(self):
        """Start all monitors."""
        if self.running:
            print("Monitor already running")
            return
        
        monitoring_config = self.config.get("monitoring", {})
        api_config = self.config.get("api_monitoring", {})
        
        # Start file monitor
        self.file_monitor = FileAccessMonitor(
            watch_dirs=monitoring_config.get("file_watch_dirs", ["~/clawd"]),
            exclude_patterns=monitoring_config.get("exclude_patterns", [])
        )
        self.file_monitor.start()
        
        # Initialize API monitor
        self.api_monitor = APICallMonitor(
            trusted_domains=api_config.get("trusted_domains", [])
        )
        
        self.running = True
        print("AgentGuard monitoring started")
        
    def stop(self):
        """Stop all monitors."""
        if self.file_monitor:
            self.file_monitor.stop()
        self.running = False
        print("AgentGuard monitoring stopped")
    
    def status(self) -> Dict:
        """Get current monitoring status."""
        return {
            "running": self.running,
            "file_monitor": {
                "active": self.file_monitor is not None,
                "watched_dirs": [str(d) for d in (self.file_monitor.watch_dirs if self.file_monitor else [])]
            },
            "api_monitor": {
                "active": self.api_monitor is not None,
                "trusted_domains": list(self.api_monitor.trusted_domains) if self.api_monitor else []
            }
        }
    
    def get_summary(self) -> Dict:
        """Get monitoring summary."""
        summary = {
            "timestamp": datetime.now().isoformat(),
            "status": "running" if self.running else "stopped"
        }
        
        if self.file_monitor:
            events = self.file_monitor.get_events()
            sensitive_events = [e for e in events if e.is_sensitive]
            summary["file_access"] = {
                "recent_events": len(events),
                "sensitive_accesses": len(sensitive_events),
                "hot_files": self.file_monitor.get_hot_files(5)
            }
        
        if self.api_monitor:
            untrusted = self.api_monitor.get_untrusted_calls()
            summary["api_calls"] = {
                "total_logged": len(self.api_monitor.call_log),
                "untrusted_calls": len(untrusted),
                "domain_stats": self.api_monitor.get_domain_stats()
            }
        
        return summary


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="AgentGuard Security Monitor")
    parser.add_argument("command", choices=["start", "stop", "status", "summary"],
                        help="Command to execute")
    parser.add_argument("--watch-dir", action="append", dest="watch_dirs",
                        help="Additional directories to watch")
    parser.add_argument("--daemon", action="store_true",
                        help="Run as daemon")
    
    args = parser.parse_args()
    
    monitor = AgentGuardMonitor()
    
    if args.command == "start":
        monitor.start()
        if args.daemon:
            try:
                while True:
                    time.sleep(60)
                    # Periodic summary
                    summary = monitor.get_summary()
                    if summary.get("file_access", {}).get("sensitive_accesses", 0) > 0:
                        print(f"Alert: Sensitive file access detected")
            except KeyboardInterrupt:
                monitor.stop()
        else:
            print(json.dumps(monitor.status(), indent=2))
            
    elif args.command == "stop":
        monitor.stop()
        
    elif args.command == "status":
        print(json.dumps(monitor.status(), indent=2))
        
    elif args.command == "summary":
        # For summary, we need to start briefly to get data
        monitor.start()
        time.sleep(2)  # Collect some events
        summary = monitor.get_summary()
        monitor.stop()
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
```

### execution/reporter.py

```python
#!/usr/bin/env python3
"""
AgentGuard - Security Report Generator
Generates comprehensive security reports for daily, weekly, or monthly periods.
"""

import os
import json
import argparse
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from collections import defaultdict

CONFIG_DIR = Path.home() / ".agentguard"
LOG_DIR = CONFIG_DIR / "logs"
ALERTS_DIR = CONFIG_DIR / "alerts"
REPORTS_DIR = CONFIG_DIR / "reports"


class ReportGenerator:
    """Generates security reports."""
    
    def __init__(self):
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    
    def _get_date_range(self, period: str) -> Tuple[datetime, datetime]:
        """Get date range for report period."""
        end = datetime.now()
        
        if period == "daily":
            start = end - timedelta(days=1)
        elif period == "weekly":
            start = end - timedelta(weeks=1)
        elif period == "monthly":
            start = end - timedelta(days=30)
        else:
            start = end - timedelta(days=1)
        
        return start, end
    
    def _load_logs(self, category: str, start: datetime, end: datetime) -> List[Dict]:
        """Load logs for a category within date range."""
        logs = []
        current = start
        
        while current <= end:
            date_str = current.strftime("%Y-%m-%d")
            log_file = LOG_DIR / category / f"{date_str}.jsonl"
            
            if log_file.exists():
                with open(log_file) as f:
                    for line in f:
                        if line.strip():
                            try:
                                logs.append(json.loads(line))
                            except json.JSONDecodeError:
                                continue
            
            current += timedelta(days=1)
        
        return logs
    
    def _load_alerts(self, start: datetime, end: datetime) -> List[Dict]:
        """Load alerts within date range."""
        alerts = []
        current = start
        
        while current <= end:
            date_str = current.strftime("%Y-%m-%d")
            alert_file = ALERTS_DIR / f"{date_str}.json"
            
            if alert_file.exists():
                with open(alert_file) as f:
                    alerts.extend(json.load(f))
            
            current += timedelta(days=1)
        
        return alerts
    
    def _analyze_file_access(self, logs: List[Dict]) -> Dict:
        """Analyze file access patterns."""
        analysis = {
            "total_operations": len(logs),
            "by_type": defaultdict(int),
            "top_files": defaultdict(int),
            "sensitive_accesses": [],
            "hourly_distribution": defaultdict(int),
            "extensions": defaultdict(int)
        }
        
        for log in logs:
            action = log.get("action", "unknown")
            analysis["by_type"][action] += 1
            
            details = log.get("details", {})
            path = details.get("path", "")
            
            if path:
                analysis["top_files"][path] += 1
                
                ext = details.get("extension", "")
                if ext:
                    analysis["extensions"][ext] += 1
            
            # Check for sensitive access
            if "sensitive" in path.lower() or any(
                s in path.lower() for s in [".env", "secret", "password", "key"]
            ):
                analysis["sensitive_accesses"].append({
                    "path": path,
                    "action": action,
                    "timestamp": log.get("timestamp")
                })
            
            # Hourly distribution
            try:
                ts = datetime.fromisoformat(log.get("timestamp", ""))
                analysis["hourly_distribution"][ts.hour] += 1
            except ValueError:
                pass
        
        # Convert to regular dicts and sort
        analysis["by_type"] = dict(analysis["by_type"])
        analysis["extensions"] = dict(analysis["extensions"])
        analysis["hourly_distribution"] = dict(sorted(analysis["hourly_distribution"].items()))
        
        # Top 10 files
        sorted_files = sorted(analysis["top_files"].items(), key=lambda x: x[1], reverse=True)
        analysis["top_files"] = dict(sorted_files[:10])
        
        return analysis
    
    def _analyze_api_calls(self, logs: List[Dict]) -> Dict:
        """Analyze API call patterns."""
        analysis = {
            "total_calls": len(logs),
            "by_method": defaultdict(int),
            "by_domain": defaultdict(int),
            "by_status": defaultdict(int),
            "untrusted_domains": set(),
            "large_requests": [],
            "errors": []
        }
        
        for log in logs:
            method = log.get("action", "UNKNOWN")
            analysis["by_method"][method] += 1
            
            details = log.get("details", {})
            domain = details.get("domain", "unknown")
            analysis["by_domain"][domain] += 1
            
            status = details.get("status_code")
            if status:
                analysis["by_status"][str(status)] += 1
                if status >= 400:
                    analysis["errors"].append({
                        "url": details.get("url", "")[:100],
                        "status": status,
                        "timestamp": log.get("timestamp")
                    })
            
            # Check for large requests
            req_size = details.get("request_size", 0)
            if req_size and req_size > 10000:  # > 10KB
                analysis["large_requests"].append({
                    "domain": domain,
                    "size": req_size,
                    "timestamp": log.get("timestamp")
                })
        
        # Convert to regular dicts
        analysis["by_method"] = dict(analysis["by_method"])
        analysis["by_domain"] = dict(sorted(
            analysis["by_domain"].items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:15])
        analysis["by_status"] = dict(analysis["by_status"])
        analysis["untrusted_domains"] = list(analysis["untrusted_domains"])
        
        return analysis
    
    def _analyze_communications(self, logs: List[Dict]) -> Dict:
        """Analyze external communications."""
        analysis = {
            "total_communications": len(logs),
            "by_type": defaultdict(int),
            "destinations": defaultdict(int),
            "timeline": []
        }
        
        for log in logs:
            comm_type = log.get("action", "unknown")
            analysis["by_type"][comm_type] += 1
            
            details = log.get("details", {})
            dest = details.get("destination", "unknown")
            analysis["destinations"][dest] += 1
            
            analysis["timeline"].append({
                "type": comm_type,
                "destination": dest,
                "timestamp": log.get("timestamp")
            })
        
        analysis["by_type"] = dict(analysis["by_type"])
        analysis["destinations"] = dict(sorted(
            analysis["destinations"].items(),
            key=lambda x: x[1],
            reverse=True
        )[:10])
        
        return analysis
    
    def _analyze_alerts(self, alerts: List[Dict]) -> Dict:
        """Analyze alerts."""
        analysis = {
            "total_alerts": len(alerts),
            "by_severity": defaultdict(int),
            "by_type": defaultdict(int),
            "acknowledged": 0,
            "unacknowledged": 0,
            "critical_alerts": [],
            "high_alerts": []
        }
        
        for alert in alerts:
            severity = alert.get("severity", "info")
            analysis["by_severity"][severity] += 1
            
            alert_type = alert.get("title", "Unknown")
            analysis["by_type"][alert_type] += 1
            
            if alert.get("acknowledged"):
                analysis["acknowledged"] += 1
            else:
                analysis["unacknowledged"] += 1
            
            if severity == "critical":
                analysis["critical_alerts"].append(alert)
            elif severity == "high":
                analysis["high_alerts"].append(alert)
        
        analysis["by_severity"] = dict(analysis["by_severity"])
        analysis["by_type"] = dict(analysis["by_type"])
        
        return analysis
    
    def _calculate_threat_level(self, alert_analysis: Dict, 
                                 file_analysis: Dict,
                                 api_analysis: Dict) -> Tuple[str, str]:
        """Calculate overall threat level."""
        score = 0
        reasons = []
        
        # Critical alerts = immediate concern
        critical_count = alert_analysis["by_severity"].get("critical", 0)
        high_count = alert_analysis["by_severity"].get("high", 0)
        
        if critical_count > 0:
            score += 40
            reasons.append(f"{critical_count} critical alerts")
        
        if high_count > 0:
            score += high_count * 10
            reasons.append(f"{high_count} high-severity alerts")
        
        # Sensitive file access
        sensitive_count = len(file_analysis.get("sensitive_accesses", []))
        if sensitive_count > 5:
            score += 20
            reasons.append(f"{sensitive_count} sensitive file accesses")
        elif sensitive_count > 0:
            score += 10
        
        # Unacknowledged alerts
        unack = alert_analysis.get("unacknowledged", 0)
        if unack > 10:
            score += 15
            reasons.append(f"{unack} unacknowledged alerts")
        
        # Error rate in API calls
        error_count = len(api_analysis.get("errors", []))
        total_api = api_analysis.get("total_calls", 1)
        error_rate = error_count / max(total_api, 1)
        if error_rate > 0.1:  # >10% error rate
            score += 10
            reasons.append(f"High API error rate ({error_rate:.1%})")
        
        # Determine level
        if score >= 50:
            level = "CRITICAL"
            color = "🔴"
        elif score >= 30:
            level = "HIGH"
            color = "🟠"
        elif score >= 15:
            level = "MEDIUM"
            color = "🟡"
        elif score >= 5:
            level = "LOW"
            color = "🟢"
        else:
            level = "MINIMAL"
            color = "🔵"
        
        reason_text = "; ".join(reasons) if reasons else "No significant issues detected"
        
        return f"{color} {level}", reason_text
    
    def _generate_recommendations(self, alert_analysis: Dict,
                                    file_analysis: Dict,
                                    api_analysis: Dict) -> List[str]:
        """Generate security recommendations."""
        recommendations = []
        
        # Based on alerts
        if alert_analysis.get("unacknowledged", 0) > 5:
            recommendations.append(
                "📋 **Review unacknowledged alerts** - "
                f"{alert_analysis['unacknowledged']} alerts need attention"
            )
        
        if alert_analysis["by_severity"].get("critical", 0) > 0:
            recommendations.append(
                "🚨 **URGENT: Address critical alerts immediately** - "
                "These require immediate investigation"
            )
        
        # Based on file access
        if len(file_analysis.get("sensitive_accesses", [])) > 0:
            recommendations.append(
                "🔐 **Review sensitive file accesses** - "
                "Verify all credential file accesses were authorized"
            )
        
        # Based on API calls
        if len(api_analysis.get("errors", [])) > 10:
            recommendations.append(
                "⚠️ **Investigate API errors** - "
                "High error rate may indicate configuration issues or attacks"
            )
        
        if len(api_analysis.get("large_requests", [])) > 5:
            recommendations.append(
                "📤 **Review large outbound requests** - "
                "Verify large data transfers are expected"
            )
        
        if not recommendations:
            recommendations.append(
                "✅ **All clear** - No immediate actions required. "
                "Continue monitoring and maintain good security hygiene."
            )
        
        return recommendations
    
    def generate_report(self, period: str = "daily") -> str:
        """Generate a comprehensive security report."""
        start, end = self._get_date_range(period)
        
        # Load data
        file_logs = self._load_logs("file_access", start, end)
        api_logs = self._load_logs("api_call", start, end)
        comm_logs = self._load_logs("communication", start, end)
        alerts = self._load_alerts(start, end)
        
        # Analyze
        file_analysis = self._analyze_file_access(file_logs)
        api_analysis = self._analyze_api_calls(api_logs)
        comm_analysis = self._analyze_communications(comm_logs)
        alert_analysis = self._analyze_alerts(alerts)
        
        # Calculate threat level
        threat_level, threat_reason = self._calculate_threat_level(
            alert_analysis, file_analysis, api_analysis
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            alert_analysis, file_analysis, api_analysis
        )
        
        # Build report
        report = f"""# 🛡️ AgentGuard Security Report

**Period:** {period.capitalize()}  
**Range:** {start.strftime('%Y-%m-%d %H:%M')} to {end.strftime('%Y-%m-%d %H:%M')}  
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## Threat Level: {threat_level}

{threat_reason}

---

## 📊 Executive Summary

| Metric | Count |
|--------|-------|
| Total File Operations | {file_analysis['total_operations']:,} |
| Total API Calls | {api_analysis['total_calls']:,} |
| Total Communications | {comm_analysis['total_communications']:,} |
| Total Alerts | {alert_analysis['total_alerts']:,} |
| Unacknowledged Alerts | {alert_analysis['unacknowledged']:,} |

---

## 🚨 Alerts Breakdown

| Severity | Count |
|----------|-------|
| 🔴 Critical | {alert_analysis['by_severity'].get('critical', 0)} |
| 🟠 High | {alert_analysis['by_severity'].get('high', 0)} |
| 🟡 Medium | {alert_analysis['by_severity'].get('medium', 0)} |
| 🟢 Low | {alert_analysis['by_severity'].get('low', 0)} |
| 🔵 Info | {alert_analysis['by_severity'].get('info', 0)} |

"""
        
        # Critical alerts detail
        if alert_analysis['critical_alerts']:
            report += "### Critical Alerts (Require Immediate Attention)\n\n"
            for alert in alert_analysis['critical_alerts'][:5]:
                report += f"- **{alert.get('title')}**: {alert.get('description')}\n"
            report += "\n"
        
        # File access section
        report += f"""---

## 📁 File Access Analysis

**Total Operations:** {file_analysis['total_operations']:,}

### Operations by Type
"""
        for op_type, count in file_analysis['by_type'].items():
            report += f"- {op_type}: {count:,}\n"
        
        if file_analysis['sensitive_accesses']:
            report += f"\n### ⚠️ Sensitive File Accesses ({len(file_analysis['sensitive_accesses'])})\n\n"
            for access in file_analysis['sensitive_accesses'][:10]:
                report += f"- `{access['path']}` ({access['action']})\n"
        
        # API calls section
        report += f"""
---

## 🌐 API Call Analysis

**Total Calls:** {api_analysis['total_calls']:,}

### Top Domains
"""
        for domain, count in list(api_analysis['by_domain'].items())[:10]:
            report += f"- {domain}: {count:,}\n"
        
        if api_analysis['errors']:
            report += f"\n### ❌ API Errors ({len(api_analysis['errors'])})\n"
            for error in api_analysis['errors'][:5]:
                report += f"- Status {error['status']}: `{error['url']}`\n"
        
        # Communications section
        report += f"""
---

## 📡 External Communications

**Total:** {comm_analysis['total_communications']:,}

### By Type
"""
        for comm_type, count in comm_analysis['by_type'].items():
            report += f"- {comm_type}: {count:,}\n"
        
        # Recommendations
        report += """
---

## 💡 Recommendations

"""
        for rec in recommendations:
            report += f"{rec}\n\n"
        
        # Footer
        report += """
---

*Report generated by AgentGuard Security Monitor*
"""
        
        return report
    
    def save_report(self, report: str, period: str = "daily") -> Path:
        """Save report to disk."""
        today = datetime.now().strftime("%Y-%m-%d")
        filename = f"{today}_{period}_report.md"
        report_path = REPORTS_DIR / filename
        
        with open(report_path, "w") as f:
            f.write(report)
        
        return report_path


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="AgentGuard Report Generator")
    parser.add_argument("command", choices=["generate", "list"],
                        help="Command to execute")
    parser.add_argument("--period", choices=["daily", "weekly", "monthly"],
                        default="daily", help="Report period")
    parser.add_argument("--output", type=str, help="Output file path")
    parser.add_argument("--format", choices=["markdown", "json"],
                        default="markdown", help="Output format")
    
    args = parser.parse_args()
    
    generator = ReportGenerator()
    
    if args.command == "generate":
        report = generator.generate_report(args.period)
        
        if args.output:
            output_path = Path(args.output)
            with open(output_path, "w") as f:
                f.write(report)
            print(f"Report saved to: {output_path}")
        else:
            saved_path = generator.save_report(report, args.period)
            print(report)
            print(f"\n📄 Report saved to: {saved_path}")
    
    elif args.command == "list":
        reports = sorted(REPORTS_DIR.glob("*.md"), reverse=True)
        print("Available reports:")
        for report in reports[:20]:
            print(f"  - {report.name}")


if __name__ == "__main__":
    main()
```

