# Tech Security Audit Skill

This skill integrates Nmap scanning functionality to perform local network vulnerability assessments.

## Features
- Local network scanning
- Vulnerability detection
- Service version detection
- OS fingerprinting

## Requirements
- Nmap must be installed and accessible in PATH
- Appropriate permissions for network scanning

## Usage
Call the skill functions to perform scans on specified targets or network ranges.

## [Additional Markdown]

### README.md

# Tech Security Audit Skill

This skill provides network vulnerability assessment capabilities through Nmap integration.

## Features

- Local network scanning
- Vulnerability detection
- Service version identification
- OS fingerprinting

## Requirements

- Nmap must be installed and accessible in PATH
- Python 3.6+
- Appropriate network permissions for scanning

## Installation

1. Install Nmap on your system
2. Ensure Nmap is in your system PATH
3. Verify installation with `nmap --version`

## Usage

```python
from tech_security_audit import run_nmap_scan

# Perform a vulnerability scan
results = run_nmap_scan("192.168.1.0/24", "vulnerability")

# Perform a service detection scan
results = run_nmap_scan("192.168.1.100", "service")

# Perform an OS detection scan
results = run_nmap_scan("192.168.1.100", "os")
```

## Scan Types

- **vulnerability**: Runs vulnerability detection scripts
- **service**: Detects services and their versions
- **os**: Performs OS fingerprinting

## Output Format

The scanner returns structured results including:
- Host information (IP, hostname, status)
- Services (port, protocol, state, service name, version)
- OS fingerprinting results
- Vulnerability findings

## Legal Notice

This tool is intended for authorized security testing only. Users are responsible for complying with all applicable laws and regulations.


## [Inlined Source Files]

### __init__.py

```python
"""
Tech Security Audit Skill Package
"""
from .nmap_scanner import run_nmap_scan

__all__ = ["run_nmap_scan"]
```

### _meta.json

```json
{
  "owner": "jacqueslauren",
  "slug": "tech-security-audit",
  "displayName": "Tech Security Audit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770696248828,
    "commit": "https://github.com/openclaw/skills/commit/a3bf0c7d9daa9b6f4a5bec220224367b984d1749"
  },
  "history": []
}
```

### nmap_scanner.py

```python
import subprocess
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional

def run_nmap_scan(target: str, scan_type: str = "vulnerability") -> Dict:
    """
    Execute an Nmap scan on the specified target.
    
    Args:
        target (str): IP address or hostname to scan
        scan_type (str): Type of scan to perform (vulnerability, service, os)
        
    Returns:
        dict: Scan results parsed from Nmap output
    """
    # Build command based on scan type
    if scan_type == "vulnerability":
        cmd = ["nmap", "-sV", "--script", "vuln", target, "-oX", "-"]
    elif scan_type == "service":
        cmd = ["nmap", "-sV", target, "-oX", "-"]
    elif scan_type == "os":
        cmd = ["nmap", "-O", target, "-oX", "-"]
    else:
        cmd = ["nmap", target, "-oX", "-"]
    
    try:
        # Run the scan
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode != 0:
            return {"error": f"Nmap scan failed with return code {result.returncode}", "stderr": result.stderr}
            
        # Parse XML output
        root = ET.fromstring(result.stdout)
        return _parse_nmap_xml(root)
    except subprocess.TimeoutExpired:
        return {"error": "Nmap scan timed out"}
    except Exception as e:
        return {"error": f"Failed to run Nmap scan: {str(e)}"}

def _parse_nmap_xml(root: ET.Element) -> Dict:
    """
    Parse Nmap XML output into a structured dictionary.
    
    Args:
        root (ET.Element): Root element of Nmap XML output
        
    Returns:
        dict: Parsed scan results
    """
    results = {
        "hosts": [],
        "scan_stats": {}
    }
    
    # Extract scan statistics
    if root.tag == "nmaprun":
        results["scan_stats"] = {
            "scanner": root.get("scanner"),
            "version": root.get("version"),
            "start_time": root.get("start"),
            "args": root.get("args")
        }
    
    # Extract host information
    for host in root.findall("host"):
        host_info = {
            "ip": "",
            "hostname": "",
            "status": "",
            "services": [],
            "os": [],
            "vulnerabilities": []
        }
        
        # Get IP address
        addresses = host.findall("address")
        for addr in addresses:
            if addr.get("addrtype") == "ipv4":
                host_info["ip"] = addr.get("addr")
                
        # Get hostname
        hostnames = host.findall("hostnames/hostname")
        if hostnames:
            host_info["hostname"] = hostnames[0].get("name")
            
        # Get status
        status = host.find("status")
        if status is not None:
            host_info["status"] = status.get("state")
            
        # Get services
        ports = host.findall("ports/port")
        for port in ports:
            service_info = {
                "port": port.get("portid"),
                "protocol": port.get("protocol"),
                "state": "",
                "service": "",
                "version": ""
            }
            
            # Port state
            state_elem = port.find("state")
            if state_elem is not None:
                service_info["state"] = state_elem.get("state")
                
            # Service info
            service_elem = port.find("service")
            if service_elem is not None:
                service_info["service"] = service_elem.get("name")
                service_info["version"] = service_elem.get("version", "")
                
            host_info["services"].append(service_info)
            
        # Get OS information
        os_matches = host.findall("os/osmatch")
        for os_match in os_matches:
            os_info = {
                "name": os_match.get("name"),
                "accuracy": os_match.get("accuracy")
            }
            host_info["os"].append(os_info)
            
        # Get vulnerability information
        scripts = host.findall("hostscript/script")
        for script in scripts:
            if script.get("id") in ["vulners", "vuln"]:
                vuln_info = {
                    "script_id": script.get("id"),
                    "output": script.get("output")
                }
                host_info["vulnerabilities"].append(vuln_info)
                
        results["hosts"].append(host_info)
        
    return results
```

### scanner_test.py

```python
#!/usr/bin/env python3
"""
Test script for the tech-security-audit skill.
This script tests the framework without requiring actual Nmap installation.
"""

import sys
import os

# Add the tech-security-audit directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from nmap_scanner import _parse_nmap_xml
import xml.etree.ElementTree as ET

def test_parser_with_sample_data():
    """Test the Nmap XML parser with sample data."""
    print("Testing Nmap XML parser with sample data...")
    
    # Sample Nmap XML output
    sample_xml = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE nmaprun>
<nmaprun scanner="nmap" args="nmap -sV example.com" start="1234567890">
    <scaninfo type="syn" protocol="tcp"/>
    <host>
        <status state="up"/>
        <address addr="192.168.1.100" addrtype="ipv4"/>
        <hostnames>
            <hostname name="example.local" type="user"/>
        </hostnames>
        <ports>
            <port protocol="tcp" portid="22">
                <state state="open"/>
                <service name="ssh" version="OpenSSH 7.9"/>
            </port>
            <port protocol="tcp" portid="80">
                <state state="open"/>
                <service name="http" version="Apache httpd 2.4.41"/>
            </port>
        </ports>
        <hostscript>
            <script id="vulners" output="CVE-2020-1234 7.5 Medium&#xa;CVE-2019-5678 5.0 Medium"/>
        </hostscript>
    </host>
    <runstats>
        <finished time="1234567900"/>
    </runstats>
</nmaprun>"""
    
    try:
        root = ET.fromstring(sample_xml)
        results = _parse_nmap_xml(root)
        
        print("Parser test successful!")
        print(f"Parsed {len(results['hosts'])} host(s)")
        
        if results['hosts']:
            host = results['hosts'][0]
            print(f"Host IP: {host['ip']}")
            print(f"Hostname: {host['hostname']}")
            print(f"Status: {host['status']}")
            print(f"Services found: {len(host['services'])}")
            print(f"Vulnerabilities found: {len(host['vulnerabilities'])}")
            
            for service in host['services']:
                print(f"  Port {service['port']}/{service['protocol']}: {service['service']} ({service['version']})")
                
            for vuln in host['vulnerabilities']:
                print(f"  Vulnerability: {vuln['script_id']}")
        
        return True
    except Exception as e:
        print(f"Parser test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("Running tech-security-audit skill test...")
    success = test_parser_with_sample_data()
    
    if success:
        print("\nSkill framework test PASSED")
        print("The tech-security-audit skill is ready to use once Nmap is properly installed.")
    else:
        print("\nSkill framework test FAILED")
```

