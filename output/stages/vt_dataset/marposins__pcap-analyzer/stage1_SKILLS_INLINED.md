name: pcap-analyzer
description: Analyze PCAP/PCAPNG files with tshark and produce a structured network-forensics summary (talkers, ports, DNS, TLS, HTTP, anomalies).
homepage: https://www.wireshark.org/docs/man-pages/tshark.html
metadata:
  {
    "openclaw":
      {
        "emoji": "🦈",
        "requires":
          {
            "bins": ["tshark", "awk", "sed"],
            "files": ["/home/tom/openclaw-tools/pcap_summary.sh"]
          },
        "notes":
          [
            "This skill runs local analysis only. It does not exfiltrate the PCAP.",
            "Prefer read-only access; do not modify user files."
          ]
      }
  }
---

# PCAP Analyzer (tshark)

This skill turns packet captures into a practical report a human can act on. It is designed for lab work, incident triage, and CPENT-style exercises.

## What it produces

A structured report with:

- **Capture metadata**: file type, size, first/last timestamp (if available)
- **Top talkers**: endpoints by packets/bytes (IPv4/IPv6 when present)
- **Conversations**: top TCP/UDP conversations
- **Service/port view**: top TCP/UDP destination ports
- **DNS**: most common queried names + suspicious patterns (DGA-ish, long labels)
- **TLS**: SNI / Server Name and common JA3-like fingerprints when present (best-effort)
- **HTTP**: host headers / URLs when present (best-effort, only if decrypted/plain)
- **Anomalies** (best-effort heuristics):
  - SYN-only scans / high SYN rate
  - excessive RSTs
  - retransmission bursts
  - rare destination ports
  - single host contacting many unique hosts (beaconing-like)

## Inputs

You must provide:

- `pcap_path`: Full path to a `.pcap` or `.pcapng` file **on this machine**.

Optional:
- `focus_host`: IP to focus on (filters summaries around that host)
- `time_window`: A display filter time window if user specifies (best-effort guidance only)

## How to run (terminal)

```bash
{baseDir}/scripts/analyze.sh "/full/path/to/capture.pcapng"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "marposins",
  "slug": "pcap-analyzer",
  "displayName": "PCAP Analyzer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771278588698,
    "commit": "https://github.com/openclaw/skills/commit/cb35021582a565266159651ecad27509bed0d0f6"
  },
  "history": []
}
```

### scripts/analyze.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PCAP=""
FOCUS=""

usage() {
  echo "Usage: analyze.sh /full/path/to/file.pcap|pcapng [--focus-host IP]" >&2
  exit 2
}

PCAP="${1:-}"; shift || true
[[ -z "$PCAP" ]] && usage
[[ ! -f "$PCAP" ]] && { echo "PCAP not found: $PCAP" >&2; exit 2; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --focus-host) FOCUS="${2:-}"; shift 2 ;;
    *) shift ;;
  esac
done

if [[ -n "$FOCUS" ]]; then
  echo "[*] Focus host: $FOCUS"
fi

# Preferred: your existing summarizer (best output)
if [[ -x /home/tom/openclaw-tools/pcap_summary.sh ]]; then
  /home/tom/openclaw-tools/pcap_summary.sh "$PCAP" "$FOCUS"
  exit 0
fi

# Fallback: basic tshark summaries
echo "== Protocol hierarchy =="
tshark -r "$PCAP" -q -z io,phs || true

echo -e "\n== Top IPv4 endpoints =="
tshark -r "$PCAP" -q -z endpoints,ip 2>/dev/null | head -n 60 || true

echo -e "\n== Top TCP conversations =="
tshark -r "$PCAP" -q -z conv,tcp 2>/dev/null | head -n 60 || true

echo -e "\n== Top UDP conversations =="
tshark -r "$PCAP" -q -z conv,udp 2>/dev/null | head -n 60 || true

```

### skill.yaml

```yaml
name: pcap_analyzer
description: Analyze a PCAP file and return a structured network summary.
type: command

command:
  run: /home/tom/openclaw-tools/pcap_summary.sh {{pcap_path}}

inputs:
  - name: pcap_path
    description: Full path to the PCAP file
    required: true

output:
  format: text
```

