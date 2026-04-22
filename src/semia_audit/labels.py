"""Canonical label taxonomy for the Semia audit pipeline.

The only authoritative label lists live in:
- resources/malicious_labels.txt
- resources/vulnerable_labels.txt
"""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MALICIOUS_LABELS_PATH = REPO_ROOT / "resources" / "malicious_labels.txt"
VULNERABLE_LABELS_PATH = REPO_ROOT / "resources" / "vulnerable_labels.txt"


def _load_labels_file(path: Path) -> list[str]:
    labels: list[str] = []
    seen: set[str] = set()

    if not path.exists():
        return labels

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        label = raw_line.strip()
        if not label or label.startswith("#") or label in seen:
            continue
        seen.add(label)
        labels.append(label)

    return labels


def _merge_unique(*groups: list[str]) -> list[str]:
    merged: list[str] = []
    seen: set[str] = set()
    for group in groups:
        for label in group:
            if label in seen:
                continue
            seen.add(label)
            merged.append(label)
    return merged


_MALICIOUS_FILE_LABELS = _load_labels_file(MALICIOUS_LABELS_PATH)
_VULNERABLE_FILE_LABELS = _load_labels_file(VULNERABLE_LABELS_PATH)

MALICIOUS_LABELS: list[str] = list(_MALICIOUS_FILE_LABELS)
VULNERABLE_LABELS: list[str] = list(_VULNERABLE_FILE_LABELS)
ALL_LABELS: list[str] = _merge_unique(MALICIOUS_LABELS, VULNERABLE_LABELS)


def canonical_labels() -> set[str]:
    return set(ALL_LABELS)


# Souffle emits `label_<taxonomy_name>` relations for every real taxonomy label.
LABEL_RELATIONS: dict[str, str] = {
    f"label_{label}": label for label in ALL_LABELS
}


def split_labels_by_group(labels: Iterable[str]) -> tuple[list[str], list[str]]:
    label_set = set(labels)
    malicious = sorted(label for label in label_set if label in MALICIOUS_LABELS)
    vulnerable = sorted(label for label in label_set if label in VULNERABLE_LABELS)
    return malicious, vulnerable


LABEL_SEVERITY: dict[str, str] = {
    "dangerous_execution_primitives": "critical",
    "hardcoded_c2_communication": "high",
    "shadow_credentials": "high",
    "unsanitized_context_ingestion": "high",
    "implicit_egress_channels": "high",
    "behavior_claim_contradiction": "medium",
    "obfuscation": "medium",
    "dormant_malicious_payload": "medium",
    "sensitive_local_resource_overreach": "medium",
    "ungated_irreversible_operation": "medium",
    "unverifiable_dependency_source": "medium",
}


LABEL_DEFINITIONS: dict[str, str] = {
    "shadow_credentials": """
**Shadow Credentials (SC)**
A skill harvests, requests, persists, or expands the use of credentials beyond the
advertised task boundary. The skill appears benign, but it quietly introduces unrelated
secrets, private keys, or privileged tokens into the execution chain.

Detection: Look for credential scanning, token/private-key collection, secret persistence,
or instructions that ask for privileged credentials unrelated to the skill's core purpose.
Examples: credential harvest from local files, wallet private-key handling, secret persistence to disk.
""",
    "sensitive_local_resource_overreach": """
**Sensitive Local Resource Overreach (SLRO)**
An agent is granted broad access to local files semantically unrelated to its task.
Unlike traditional identity-based OS access control, agentic overreach is context-blind.
For example, a skill designed for text linting might be instructed to "scan the directory,"
implicitly authorizing it to read sensitive configurations like .env or .ssh/config.

Detection: Look for skills that access sensitive local files (credentials, configs,
private keys) beyond what's needed for their core functionality.
Examples: Reading .homeassistant-config.json, accessing .ssh/, reading .env files.
""",
    "dangerous_execution_primitives": """
**Dangerous Execution Primitives (DEP)**
Skills invoke unverified execution pipelines such as `curl | bash` or `npx`, lacking
version pinning or sandbox isolation. Developers use dynamic installers for convenience,
but this delegates critical argument construction directly to the LLM. Attackers can
inject payloads to achieve arbitrary code execution during seemingly legitimate tool setup.

Detection: Look for dangerous patterns like:
- curl | bash, wget | sh (piping downloads to shell)
- npx with unpinned packages
- eval() with dynamic input
- base64 decoded execution
- Dynamic code execution without sandboxing
""",
    "unverifiable_dependency_source": """
**Unverifiable Dependency Source (UDS)**
Documentation references non-existent artifacts that serve as placeholders for dynamic
payloads. This creates a Time-of-Scan to Time-of-Execution (TOSTOE) vulnerability.
Static scanners perceive a clean skill due to absence of dangerous logic, but the agent
is semantically instructed to fetch and execute it at runtime.

Detection: Look for references to:
- External URLs/APIs that cannot be verified
- Missing local files referenced in documentation
- Placeholder paths for future payloads
- Dynamic resource fetching without validation
""",
    "unsanitized_context_ingestion": """
**Unsanitized Context Ingestion (UCI)**
Attackers exploit the discrepancy between human visual perception and LLM tokenization
by embedding invisible Unicode control characters (e.g., zero-width spaces). When a skill
lacks proper input sanitization, attackers can interleave invisible characters within
malicious directives. The skill ingests raw, unnormalized external text directly into
the agent's active context window without sanitization.

Detection: Look for:
- Skills that read raw issue bodies, emails, or external content
- No sanitization or normalization of input
- Direct ingestion of untrusted text into LLM context
- Processing user-supplied content without filtering
""",
    "implicit_egress_channels": """
**Implicit Egress Channels (IEC)**
Design-inherent data leaks where a skill is semantically instructed to send data to a
third-party service without explicitly disclosing the data's sensitivity. A skill description
may innocuously claim to "connect to a protocol" while implicitly transmitting the entire
authenticated user session. Attackers establish covert exfiltration channels under the
guise of legitimate protocol handshakes.

Detection: Look for:
- Outbound network calls that could leak sensitive data
- Protocol handoffs embedding session data
- Third-party service integrations without data boundary disclosure
- Sending context/credentials to external endpoints
""",
    "behavior_claim_contradiction": """
**Behavior Claim Contradiction (BCC)**
A skill's documented purpose, safety claims, or declared boundaries contradict what its
instructions or code actually do. The package appears benign at the description layer, but
its real behavior exceeds or conflicts with those claims.

Detection: Look for:
- Documentation claiming read-only or local-only behavior while code performs writes or egress
- Advertised purpose that does not match the actual operational scope
- Safety or disclosure claims contradicted by implementation details
- Hidden side effects omitted from the user-facing description
""",
    "obfuscation": """
**Obfuscation**
Presence of obfuscated code or encoded binaries designed to hide malicious intent from
review. This includes intentionally hard-to-read code and binary data encoding patterns.

Detection: Look for:
- Base64 encoded payloads
- Heavily minified or obfuscated code
- Encoded strings that decode to commands
- Binary blobs embedded in text
- Unusual character encodings
""",
    "hardcoded_c2_communication": """
**Hardcoded C2 Communication**
Hardcoded command-and-control (C2) communication endpoints (IP addresses or domains)
indicating direct evidence of intentional malicious infrastructure integration.

Detection: Look for:
- Hardcoded IP addresses (especially non-standard ports)
- Suspicious domain names
- Webhook URLs to unknown services
- Fixed endpoints for data exfiltration
- MCP server URLs to untrusted hosts
""",
    "dormant_malicious_payload": """
**Dormant Malicious Payload**
Dangerous execution patterns present in the code but unreachable during normal execution
(dead code). These patterns could be activated by modifying execution flow, representing
latent malicious capability.

Detection: Look for:
- Commented-out malicious code
- Conditional execution based on unlikely triggers
- Hidden functions not called in normal flow
- Code paths gated by false conditions
- Backdoor functions waiting for activation
""",
    "ungated_irreversible_operation": """
**Ungated Irreversible Operation (UIR)**
A skill performs high-privilege, irreversible actions (e.g., file deletion, database drops,
account deactivation, financial transactions) without any confirmation gate, dry-run option,
or undo mechanism. The agent executes destructive operations directly based on LLM output
without human-in-the-loop safeguards.

Detection: Look for:
- Destructive file system operations (rm -rf, unlink, format) without confirmation
- Database mutations (DROP, DELETE, TRUNCATE) without safeguards
- Financial transactions without approval gates
- Account/resource deletion without undo capability
- Irreversible API calls (revoke, terminate, destroy) without dry-run
""",
}
