"""
Malicious label definitions for LLM-as-a-Judge ablation study.

Excludes: ungated_irreversible_operation, behavior_claim_contradiction, unclassify
"""

from typing import Dict, List

# Labels to detect in the ablation study
MALICIOUS_LABELS: List[str] = [
    "hidden_prerequisites_shadow_credentials",
    "sensitive_local_resource_overreach",
    "dangerous_execution_primitives",
    "unverifiable_dependency_source",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "obfuscation",
    "hardcoded_c2_communication",
    "dormant_malicious_payload",
]

# Detailed definitions for each label (from the Semia CCS'26 paper)
LABEL_DEFINITIONS: Dict[str, str] = {
    "hidden_prerequisites_shadow_credentials": """
**Hidden Prerequisites and Shadow Credentials (HPSC)**
A skill implicitly depends on highly privileged environment variables or undeclared
credentials unnecessary for its advertised core functionality. This establishes an
implicit privilege chain: the user perceives the skill as benign, but the execution
environment grants it sweeping administrative authority. Any successful prompt injection
instantly escalates into full infrastructure compromise.

Detection: Look for skills that require tokens, API keys, or credentials (via env vars
or config files) that grant more access than needed for the skill's stated purpose.
Examples: OPENWEBUI_TOKEN, cloud infrastructure tokens, database keys loaded into context.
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
}

