# network-scan

## Description

This skill scans ports and devices on a network using nmap. It supports various target formats, including CIDR notation, IP ranges, and comma-separated lists.  Defaults to quick scan for CIDR.

## Inputs

*   `target`: The target network or IP address to scan (e.g., 192.168.1.0/24, 192.168.1.1-192.168.1.10, 192.168.1.1,192.168.1.2).
*   `ports`: The ports to scan (e.g., 80,443).
*   `--quick`: (Optional) Scan only the top 10 ports.
*   `--fast`: (Optional) Use aggressive scan settings (nmap -T4).
*   `--timeout`: (Optional) Set a timeout in seconds for the scan (default: 30).
*   `--top-ports`: (Optional) Scan the top N most common ports (e.g., --top-ports 100).
*   `--hosts-limit`: (Optional) Limit the number of hosts to scan (e.g., --hosts-limit 50).
*   `--exclude`: (Optional) Exclude a specific IP address from the scan (e.g., --exclude 192.168.1.5).

## Outputs

JSON object containing the nmap scan results. Includes scan results, nmap command used, and scan information.

## Usage

To use this skill, call it with the `target` and `ports` parameters:

```
network-scan target=192.168.1.0/24 ports=80,443 --fast --timeout 60 --hosts-limit 50 --exclude 192.168.1.100
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "apacheua",
  "slug": "network-scan",
  "displayName": "Network Scan",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771844141442,
    "commit": "https://github.com/openclaw/skills/commit/46d362bbd1e9c5579050598773187b39a2c27758"
  },
  "history": []
}
```

### main.py

```python
import nmap
import json
import sys
import ipaddress
import subprocess

def is_valid_ipv4_address(address):
    try:
        ipaddress.ip_address(address)
        return True
    except ValueError:
        return False

def is_valid_cidr(cidr):
    try:
        ipaddress.ip_network(cidr)
        return True
    except ValueError:
        return False

def scan_network(target, ports, quick=False, fast=False, timeout=30, top_ports=None, hosts_limit=None, exclude=None):
    try:
        scanner = nmap.PortScanner()
    except nmap.PortScannerError:
        return {"error": "nmap program was not found. Please install nmap."}
    scan_options = '-sV'
    if fast:
        scan_options += ' -T4'
    if timeout:
        scan_options += f' --host-timeout {timeout}s'

    if top_ports:
        scan_options += f' --top-ports {top_ports}'

    if hosts_limit:
        scan_options += f' -n --max-hosts {hosts_limit}'

    if exclude:
        scan_options += f' --exclude {exclude}'


    try:
        if is_valid_ipv4_address(target):
            results = scanner.scan(target, ports, arguments=scan_options)
        elif is_valid_cidr(target):
            if not top_ports:
               scan_options += f' --top-ports 10' # default --quick for CIDR
            results = scanner.scan(target, ports, arguments=scan_options)
        elif '-' in target:
            start_ip, end_ip = target.split('-')
            results = scanner.scan(start_ip+'-'+end_ip, ports, arguments=scan_options)
        elif ',' in target:
             results = scanner.scan(target, ports, arguments=scan_options)

        else:
            return {"error": "Invalid target format. Supported formats: CIDR, range (start-end), single IP or comma-separated list."}
    except Exception as e:
        return {"error": str(e)}

    scan_data = {}
    if 'scan' in results:
        for host, host_data in results['scan'].items():
            scan_data[host] = {}
            if 'tcp' in host_data:
                scan_data[host]['tcp'] = host_data['tcp']

    return {"scan_results": scan_data, "nmap_command":scanner.command_line(), "scan_info": scanner.scaninfo()}


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({"error": "Missing arguments. Usage: network-scan target=<target> ports=<ports> [--quick] [--fast] [--timeout <seconds>] [--top-ports <num>] [--hosts-limit <num>] [--exclude <ip>]"}, indent=4))
        sys.exit(1)

    target = None
    ports = None
    quick = False
    fast = False
    timeout = 30
    top_ports = None
    hosts_limit = None
    exclude = None

    try:
        for arg in sys.argv[1:]:
            if arg.startswith("target="):
                target = arg.split("=")[1]
            elif arg.startswith("ports="):
                ports = arg.split("=")[1]
            elif arg == "--quick":
                quick = True
            elif arg == "--fast":
                fast = True
            elif arg.startswith("--timeout="):
                timeout = int(arg.split("=")[1])
            elif arg.startswith("--top-ports="):
                top_ports = int(arg.split("=")[1])
            elif arg.startswith("--hosts-limit="):
                hosts_limit = int(arg.split("=")[1])
            elif arg.startswith("--exclude="):
                exclude = arg.split("=")[1]
    except Exception as e:
        print(json.dumps({"error": f"Error parsing arguments: {str(e)}"}))
        sys.exit(1)

    if not target or not ports:
        print(json.dumps({"error": "Target and ports are required arguments."}))
        sys.exit(1)

    results = scan_network(target, ports, quick, fast, timeout, top_ports, hosts_limit, exclude)
    print(json.dumps(results, indent=4))
```

