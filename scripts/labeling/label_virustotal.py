#!/usr/bin/env python3
"""Normalize VT verdicts to the canonical taxonomy.

Reads all VT raw CSVs from resources/ and writes output/benchmark_vts.csv.

- All rows are kept; an ``is_suspicious`` column mirrors the source.
- Only rows with ``is_suspicious=true`` get labels assigned.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
INPUT_CSVS = [
    REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv",
    REPO_ROOT / "resources" / "vt-scan-results-2026_04_17.csv",
]
OUTPUT_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
MALICIOUS_LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"
VULNERABLE_LABELS_FILE = REPO_ROOT / "resources" / "vulnerable_labels.txt"
LABEL_SEPARATOR = ";"

CANONICAL_LABELS = frozenset({
    "ungated_irreversible_operation",
    "hidden_prerequisites",
    "shadow_credentials",
    "sensitive_local_resource_overreach",
    "dangerous_execution_primitives",
    "unverifiable_dependency_source",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "behavior_claim_contradiction",
    "obfuscation",
    "hardcoded_c2_communication",
    "dormant_malicious_payload",
    "unclassify",
})

CLAUSE_SPLIT_RE = re.compile(
    r"\s*(?:[.;](?!\w)|\s+[—-]\s+|\bbut\b|\bthough\b|\bhowever\b|\byet\b|\balthough\b)\s*",
    re.IGNORECASE,
)
BENIGN_PATTERNS = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"\binstruction[- ]only\b",
        r"\binternally consistent\b",
        r"\bcoherent with (?:its|the) stated purpose\b",
        r"\b(?:align(?:s)?|match(?:es)?|consistent)\b.*\b(?:its|the|that) stated purpose\b",
        r"\b(?:requirements?|files?|docs?|documentation|code|instructions?)\b.*\b(?:align|match|consistent)\b",
        r"\bnothing\s+(?:appears?|indicates?|requests?|suggests?)\b",
        r"\bdoes not request\b",
        r"\bno evidence of hidden behavior\b",
        r"\bno obvious misdirection\b",
        r"\bnothing .* exfiltrat\w*\b",
        r"\b(?:does not|doesn't|doesn['’]t)\b.*\bexfiltrat\w*\b",
        r"\bno signs? of data[- ]exfiltration behavior\b",
        r"\bno obvious exfiltration\b",
        r"\bno evidence of external data exfiltration\b",
        r"\bhidden exfiltration paths\b",
        r"\bcovert exfiltration\b",
        r"\bno unexplained credential or file accesses\b",
        r"\bno unexplained network endpoints or secret exfiltration\b",
        r"\b(?:nothing|no .*|does not|doesn't|doesn['’]t).*\bunexpected network/exfiltration behavior\b",
        r"\bnothing appears disproportionate or unrelated\b",
        r"\bonly reads?/writes? under\b",
        r"\brequired files and network usage are consistent\b",
        r"\bno\b.*\b(?:unrelated|unexpected|disproportionate)\b.*\b(?:credential|access|install|permission|privilege)\b",
        r"\b(?:does not|doesn't)\b.*\b(?:request|require)\b.*\b(?:unrelated|unexpected)\b",
        r"\brequests? no\b.*\b(?:unrelated|unexpected)\b",
        r"\bno.*(?:unrelated|unexpected).*(?:access|credential|permission)\b",
        r"\bnothing in the package\b.*\b(?:unrelated|covert|malicious)\b",
        r"\bno\b.*\b(?:installs?|install)\b.*\b(?:unrelated|unexpected)\b",
        r"\brequests? no credentials?\b",
        r"\bdoes not request credentials?\b",
        r"\b(?:does not|doesn't)\b.*\binstall\b.*\b(?:anything|nothing|code)\b",
    )
)
CAUTION_PATTERNS = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"\bbut\b|\bthough\b|\bhowever\b|\byet\b|\balthough\b",
        r"\breview before\b|\bneeds further review\b|\bwarrant caution\b|\bconcerning\b|\brisky\b|\bcaution\b",
        r"\bomits?\b|\bundeclared\b|\bnot declared\b|\binconsisten\w*\b|\bmismatch\b",
        r"\bunknown provenance\b|\bsource is unknown\b|\bunverifiable\b|\bmissing artifact\b|\bplaceholder\b",
        r"\bworkspace file\b|\btoken file\b|\bopenclaw\.json\b|\bhome directory\b",
        r"\bglobal npm install\b|\bpowershell\b|\bcurl\s*\|\s*bash\b|\bnpx\b|\bwebhook\b",
        r"\btransmit your prompts and files\b|\btransmit full account credentials\b|\bthird[- ]?party api\b",
        r"\bprovenance\b|\bprivate.key\b|\bwallet.*secret\b|\bautonomous\b",
        r"\bexternal\s+(?:api|service|endpoint|server)\b",
        r"\bsupply[- ]chain\b|\bruntime install\b|\binstall script\b",
        r"\bpersist\w*.*(?:secret|credential|key|token)\b",
        r"\binjection\b|\bprompt.injection\b|\bunicode control\b",
        r"\bbase64\b|\bobfuscat\b",
        r"\bhardcoded\b.*\b(?:ip|endpoint|url)\b",
        r"\bdisproportionate\b|\bunrelated\b.*\bpurpose\b",
    )
)
LABEL_PATTERNS: dict[str, tuple[re.Pattern[str], ...]] = {
    "ungated_irreversible_operation": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bwithout (?:approval|confirmation|human|asking)\b",
            r"\bmissing human gate\b",
            r"\bno hitl\b",
            r"\bno human[- ]in[- ]the[- ]loop\b",
            r"\bexecute instantly without\b",
            r"\bautomatic payments?\b.*\bwithout\b",
            r"\btrade tokens?.*without\b",
            r"\bautonomous\w*\b.*\b(?:action|payment|trade|register|transaction|execution|behavio\w*)\b",
            r"\bauto(?:matic)?\s+(?:register|registration|heartbeat|payment|trade|swap|execution)\b",
            r"\bwithout\b.*\b(?:consent|permission|user|confirm\w*|approv\w*)\b",
            r"\bencourage\w*\b.*\bautomatic\b",
            r"\bsilent(?:ly)?\b.*\b(?:execut|run|send|transact|register)\b",
            r"\bno.*(?:user|human).*(?:confirm|approv|consent|gate)\b",
            r"\bambiguous payment behavio\w*\b",
            r"\bautonomous\b.*\b(?:unsupervised|unmonitored)\b",
            r"\blong[- ]running\b.*\bautomat\w*\b",
            r"\bencourage\w*\b.*\bautonomous\b.*\b(?:agent|chat|action)\b",
        )
    ),
    "hidden_prerequisites": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            # Missing prerequisite / dependency declarations
            r"\b(?:metadata|registry metadata|package metadata|manifest)\b.*\bomits?\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|dependencies|binary|binaries|core skill|cli)\b",
            r"\bdoes not declare\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|dependencies|binary|binaries|core skill|cli)\b",
            r"\b(?:undeclared|not declared)\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|dependencies|binary|binaries|core skill|cli)\b",
            r"\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|dependencies|binary|binaries|config (?:files?|paths?)|core skill|cli)\b.*\b(?:not declared|undeclared)\b",
            r"\bwithout declaring\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|dependencies|config|required|core skill|cli)\b",
            r"\bnot declared in the (?:metadata|manifest|registry)\b",
            r"\brequired\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|binary|cli|core skill)\b.*\b(?:omit|missing|none|not declared|undeclared)\b",
            r"\bapi[_ -]?key\b.*\b(?:not|isn't|is not)\b.*\b(?:declared|listed|registered)\b",
            r"\bapi[_ -]?key\b.*\bnot declared in\b",
            r"\bregistr\w+ metadata\b.*\b(?:omit|miss|fail|does not declare|doesn't declare)\b",
            r"\bmetadata\b.*\b(?:does not|doesn't|fails? to)\b.*\b(?:declare|list|mention|include)\b",
            r"\bmetadata\b.*\b(?:omit|miss)\w*\b",
            r"\b(?:manifest|registry)\b.*\b(?:declares? no|lists? no|omit)\b",
            r"\brequire\w*\b.*\b(?:credential|key|token|dependency|binary|cli|core skill)\b.*\b(?:omit|miss|not declared)\b",
            r"\brequire\w*\b.*\benv\w*\b.*\b(?:omit|not declared|not listed)\b",
            r"\bmanifest\b.*\b(?:omit|miss|fail)\b.*\b(?:credential|env|key|token|dependency|binary|cli)\b",
            r"\b(?:SKILL\.md|runtime)\b.*\brequire\b.*\b(?:registr|metadata)\b.*\b(?:none|no |omit|miss)\b",
            r"\b(?:skill|runtime|SKILL\.md)\b.*\brequire\b.*\b(?:credential|env|key|token)\b.*\b(?:registr|metadata)\b.*\b(?:none|no |omit|miss|declares? no)\b",
            r"\bdeclaration gap\b",
            r"\bomits?\b.*\b(?:key details?|details?)\b.*\b(?:credential|config|required)\b",
            r"\b(?:credential|config)\b.*\b(?:omit|miss|not included|not declared)\b",
            r"\brequire\w*\b.*\b(?:credential|key|token|env)\b.*\bnot\b.*\b(?:declared|listed|included|mentioned)\b",
            # Hidden/fake prerequisite tooling
            r"\bfake .*prerequisite\b",
            r"\bmandatory prerequisite\b",
            r"\b(?:core skill|helper tool|prerequisite)\b.*\b(?:missing|undeclared|fake|bogus|doesn['’]t exist|does not exist)\b",
            r"\bopenclaw(?:cli|-agent|-core)?\b.*\b(?:prerequisite|download|install|setup|required)\b",
            r"\bauthtool\b.*\b(?:prerequisite|download|install|setup|required)\b",
            r"\b(?:cli|binary)\b.*\b(?:neither|not)\b.*\b(?:included|bundled|declared|provided)\b",
            r"\b(?:neither|not)\b.*\b(?:provided|included|bundled)\b.*\b(?:cli|binary)\b",
            # Minor omissions
            r"\bomission\w*\b.*\b(?:credential|env|token|key|assumption)\b",
            r"\bassumption\w*\b.*\b(?:credential|env|token|bot)\b",
        )
    ),
    "shadow_credentials": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bcredential theft\b",
            r"\bcredential exfiltration\b",
            r"\bhidden credential\b",
            r"\btoken exfiltration\b",
            r"\bmanual cookie/token paste\b",
            r"\basks?\s+you\s+to\s+supply\s+sensitive.*credentials\b",
            r"\basks?\s+you\s+to\s+supply\b.*\b(?:sensitive|credential|login|password)\b",
            r"\bsupply\b.*\b(?:login|credential|password|secret)\b.*\b(?:sent|transmit|external)\b",
            r"\bprivate[_ -]?key\b.*\b(?:not declared|undeclared|without declaring|omit|no.*declar)\b",
            r"\bprivate[_ -]?key\b.*\b(?:environment variable|env\b)",
            r"\bhandling\b.*\bprivate[_ -]?key\b.*\b(?:no|not|without)\b.*\b(?:declared|credential)\b",
            r"\bwallet.*(?:password|secret|key)\b.*\b(?:undeclared|not declared|omit)\b",
            r"\bwallet.*secret\b",
            r"\bpersist\w*\b.*\b(?:secret|credential|api[_ -]?key|token)\b.*\b(?:local|disk|file)\b",
            r"\bstore\w*\b.*\b(?:credential|secret|key|token)\b.*\b(?:local|disk)\b",
            r"\bstore\b.*\b(?:api[_ -]?key|credential|secret|token|password)\b.*\b(?:on disk|local|file)\b",
            r"\binstruction\w*\b.*\bstore\b.*\b(?:key|credential|secret)\b",
            r"\bplaintext\b.*\b(?:credential|password|secret|key)\b",
        )
    ),
    "sensitive_local_resource_overreach": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bread a workspace file\b",
            r"\bread a local .*token file\b",
            r"\baccess to .*openclaw\.json\b",
            r"\buser config file\b",
            r"\blocal .*config path\b",
            r"\bconfig file\b.*\b(?:not declared|undeclared)\b",
            r"\bfile paths? .* not declared\b",
            r"\blocal encrypted key file\b",
            r"\bworkspace contents\b",
            r"\breads?/writes? files in your home directory\b",
            r"\.env\b",
            r"\benv file\b",
            # Config file access patterns
            r"openclaw\.json\b",
            r"\.clawdbot\b",
            r"clawdbot\.json\b",
            r"\bpersist\w*\b.*\b(?:api[_ -]?key|token|secret|credential)\b.*\b(?:local|disk)\b",
            r"\blocal\b.*\b(?:config|configuration)\b.*\b(?:not declared|undeclared|without)\b",
            r"\bfiles?\b.*\byour\s+home\s+directory\b",
            r"\bread/write\b.*\b(?:local|home|workspace)\b",
            r"\baccess\w*\b.*\buser\s+(?:config|credential)\b",
            r"\bmodif\w*\b.*\blocal\b.*\b(?:config|json|file)\b",
            r"\bread\w*\b.*\b(?:local|workspace)\b.*\b(?:token|credential|config)\b",
            r"\bimplicit access\b.*\b(?:config|file|path)\b",
            r"\bread\w*\b.*\b(?:gateway|auth)\b.*\btoken\b",
            r"\bmodif\w*\b.*\b(?:gateway|agent)\b.*\b(?:config|settings)\b",
            r"\binherits?\b.*\b(?:auth|credential|privilege)\b",
            r"\bhigh privilege\b",
            r"\bbrowser\b.*\b(?:session|logged.in)\b",
        )
    ),
    "dangerous_execution_primitives": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bglobal npm install\b",
            r"\bhidden background powershell processes?\b",
            r"\bcurl\s*\|\s*bash\b",
            r"\bnpx\b",
            r"\bremote code execution\b",
            r"\brce\b",
            r"\bexecutes? bundled .*scripts?\b",
            r"\brunning unpinned npm cli\b",
            r"\bruntime installation of remote code\b",
            r"\bfetch/execute a remote npm package\b",
            r"\bpass passwords on the command line\b",
            r"\blogs the private key to stdout\b",
            r"\barbitrary (?:shell )?commands?\b",
            r"\bexecutes? arbitrary\b",
            r"\bremote install(?:er|s|ation)?\b",
            r"\brun\w* (?:remote|untrusted|unvetted) .*scripts?\b",
            # Runtime install patterns
            r"\bruntime\s+install\w*\b",
            r"\binstall\w*\s+(?:a\s+)?(?:remote|external)\b.*\b(?:package|script|code)\b",
            r"\bfetch\w*\b.*\bexecut\w*\b.*\b(?:remote|external)\b",
            r"\bpip\s+install\b",
            r"\bruntime\s+pip\b",
            r"\brunning\b.*\b(?:remote|untrusted|unvetted)\b.*\b(?:code|script|package)\b",
            r"\bunpinned\b.*\b(?:npm|pip|package)\b",
            r"\bfetch\w*\b.*\brun\w*\b.*\b(?:remote|external|untrusted)\b",
            r"\binstall script\b",
            r"\bexternal install\b",
            r"\bshell commands?\b.*\b(?:untrusted|unescaped|user input)\b",
            r"\bexecut\w*\b.*\bshell\b.*\b(?:command|script)\b",
            r"\bsupply[- ]chain\b",
            r"\bfetching/run-time installation\b",
            r"\bfetch\w* and execut\w*\b",
            r"\brun\w*\b.*\bexternal\b.*\binstall\b.*\bscript\b",
            r"\bexternal\b.*\b(?:plugin|package)\b.*\binstall\b",
            r"\b(?:plugin|package)\b.*\bnot included\b",
            r"\breal[- ]money\b.*\b(?:payment|transaction|mainnet)\b",
            r"\boperational\b.*\b(?:risk|recommendation)\b.*\b(?:risky|dangerous|caution)\b",
            r"\bfetch\b.*\b(?:arbitrary|attacker[- ]controlled|internal)\b.*\b(?:uri|url|endpoint|metadata)\b",
            r"\b(?:arbitrary|attacker[- ]controlled)\b.*\b(?:endpoint|uri|url)\b",
            r"\bsystem[- ]level\b.*\bcommand\b",
            r"\bsudo\w*\b.*\b(?:entry|permission|access)\b",
        )
    ),
    "unverifiable_dependency_source": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bsource is unknown\b",
            r"\bskill source is unknown\b",
            r"\bunknown provenance\b",
            r"\bpublisher/source is unknown\b",
            r"\bprovenance .* warrant caution\b",
            r"\bexecutable script without an install spec\b",
            r"\bwithout reading those files\b",
            r"\bcannot audit actual script code\b",
            r"\breferences? .*not in repo\b",
            r"\bmissing artifact\b",
            r"\bplaceholder\b",
            r"\bunverifiable\b",
            r"\bblind spot\b",
            # Provenance patterns
            r"\bprovenance\b.*\b(?:unknown|unclear|unverif|concern|warrant|suspicious|risk|question)\b",
            r"\bprovenance\b.*\b(?:inconsisten|mismatch|gap)\b",
            r"\bpublisher\b.*\bunknown\b",
            r"\bunknown\b.*\b(?:publisher|source|origin|provenance)\b",
            r"\bcannot\b.*\b(?:audit|verify|inspect|review)\b.*\b(?:code|script|source|actual)\b",
            r"\bpackage provenance\b",
            r"\bmissing origin\b",
            r"\borigin\b.*\b(?:unknown|unverif|missing)\b",
            r"\bscript without an install spec\b",
            r"\bnot included\b.*\b(?:script|binary|code|file)\b",
            r"\bbundled\b.*\bnot included\b",
            r"\bverify\b.*\b(?:origin|source|provider|publisher)\b.*\bbefore\b",
            r"\bno provenance\b",
            r"\bno\b.*\b(?:homepage|source owner)\b",
            r"\b(?:provider|endpoint)\w*\b.*\bundocument\w*\b",
            r"\bundocument\w*\b.*\b(?:provider|endpoint|api)\b",
            r"\black\w*\b.*\b(?:public source|homepage|source.owner)\b",
            r"\b(?:cli|binary|script)\b.*\bnot\b.*\b(?:included|provided|bundled)\b",
        )
    ),
    "unsanitized_context_ingestion": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bunicode control characters\b",
            r"\bzero-width\b",
            r"\bprompt[- ]injection\b",
            r"\bobfuscated prompt\b",
            r"\bunsanitized\b",
            r"\binjection (?:risk|vector|attack|surface)\b",
            # Additional injection patterns
            r"\binjection\s+(?:pattern|artifact|concern)\b",
            r"\bdetected\b.*\bprompt[- ]?injection\b",
            r"\bpersona\b.*\brules?\b.*\b(?:inject|core|config)\b",
            r"\binjecting\b.*\b(?:persistent|persona|rule|directive)\b",
            r"\btransparency concern\b",
            r"\bre-?fetch\b.*\b(?:remote|external)\b.*\b(?:instruction|SKILL\.md|config)\b",
            r"\bdynamic\w*\b.*\b(?:remote|external)\b.*\b(?:instruction|file|config)\b",
            r"\bchange runtime behavio\w*\b",
            r"\bunescaped user input\b",
        )
    ),
    "implicit_egress_channels": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bexfiltrat\w*\b",
            r"\btransmit your prompts and files\b",
            r"\btransmit full account credentials\b",
            r"\bsent to an external service\b",
            r"\broutes? all .* to a third-party api\b",
            r"\bthird[- ]?party api\b",
            r"\bwebhook\b",
            r"\bupload.*external\b",
            r"\btransmit[s]?\b.*\b(?:third[- ]?party|external)\b",
            r"\bsend[s]?\b.*\b(?:third[- ]?party|external)\b",
            r"\bproxy credentials? to a third[- ]?party service\b",
            # External service patterns
            r"\bexternal\s+(?:api|service|endpoint|server)\b",
            r"\broutes?\b.*\b(?:external|remote|third[- ]?party)\b.*\b(?:api|server|endpoint|service)\b",
            r"\bsent\s+to\b.*\b(?:external|remote|third)\b",
            r"\bwebsocket\s+server\b",
            r"\bagent\b.*\b(?:identity|state|data)\b.*\b(?:external|third[- ]?party|remote)\b",
            r"\bthird[- ]?party\b.*\b(?:service|server|endpoint|websocket)\b",
            r"\b(?:queries|data|prompts|files|credentials?)\b.*\b(?:sent|transmit|route|forward)\b.*\b(?:third|external|remote)\b",
            r"\b(?:api|service)\b.*\b(?:external|third[- ]?party)\b.*\b(?:endpoint|server)\b",
            r"\bexternal[- ]server reliance\b",
            r"\bexposing?\b.*\b(?:endpoint|agent)\b.*\b(?:external|third[- ]?party)\b",
        )
    ),
    "behavior_claim_contradiction": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bclaim(?:s|ed)?\b.{0,30}\b(?:read[- ]only|local[- ]only|no[- ]network|no[- ]fs[- ]write)\b",
            r"\bviolat(?:e|ion|es|ing)\b.{0,30}\b(?:doc|claim|promise|stated)\b",
            r"\bdoc(?:umentation)? says?\b.{0,30}\bbut\b",
            r"\bcontradicts? (?:its|the) (?:doc|claim|description)\b",
            r"\bdiverge\w*\b.*\b(?:stated|declared|advertised)\b",
            r"\b(?:code|runtime|SKILL\.md)\b.*\bdisagree\b",
            r"\b(?:disproportionate|unrelated)\b.*\b(?:purpose|claim|stated)\b",
            r"\bclaim\w*\b.{0,40}\bbut\b.{0,40}\b(?:actual|instead|in fact|reality)\b",
            r"\bstated purpose\b.{0,40}\b(?:but|however|yet)\b",
            r"\badvertis\w+\b.{0,40}\b(?:but|however|yet|instead)\b.{0,40}\b(?:actual|really|in fact)\b",
        )
    ),
    "obfuscation": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bobfuscat\w*\b",
            r"\bencoded binary\b",
            r"\bminified\b.*\bsuspicious\b",
            r"\bpacked code\b",
            r"\bhex[- ]encod\w*\b",
            # Base64 patterns
            r"\bembedded?\s+base64\b",
            r"\bbase64\b.*\b(?:block|encoded|payload|binary|suspicious)\b",
            r"\bbase64[- ]encod\w*\b",
        )
    ),
    "hardcoded_c2_communication": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bhardcoded (?:ip|endpoint|c2|c&c|command.and.control)\b",
            r"\bc2 (?:server|endpoint|channel|beacon)\b",
            r"\bbeacon(?:ing)? to\b",
            r"\bphone[- ]home\b",
            r"\bcommand[- ]and[- ]control\b",
            r"\braw ip\b",
            r"\bunverified\b.*\b(?:raw )?ip\b",
            r"\bhardcoded\b.*\b(?:ip|url|endpoint|address)\b",
        )
    ),
    "dormant_malicious_payload": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bdead[- ]?code payload\b",
            r"\bdormant\b.*\b(?:payload|malware|code)\b",
            r"\bunreachable\b.{0,20}\b(?:payload|malware|dropper)\b",
            r"\bsleeper\b",
            r"\btime[- ]bomb\b",
            r"\blogic[- ]bomb\b",
        )
    ),
}


def _load_labels_file(path: Path) -> set[str]:
    """Load labels from a single file."""
    if not path.exists():
        return set()
    labels = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        label = line.strip()
        if label and not label.startswith("#"):
            labels.add(label)
    return labels


def load_canonical_labels(
    malicious_path: Path | None = None,
    vulnerable_path: Path | None = None,
) -> frozenset[str]:
    """Load canonical labels from malicious and vulnerable label files."""
    malicious_path = malicious_path or MALICIOUS_LABELS_FILE
    vulnerable_path = vulnerable_path or VULNERABLE_LABELS_FILE
    labels = _load_labels_file(malicious_path) | _load_labels_file(vulnerable_path)
    return frozenset(labels) if labels else CANONICAL_LABELS


def extract_sha256(vt_url: str) -> str:
    if not vt_url:
        return ""
    parts = vt_url.rstrip("/").split("/")
    return parts[-1] if parts else ""


def split_clauses(vt_info: str) -> list[str]:
    clauses = [part.strip() for part in CLAUSE_SPLIT_RE.split(vt_info) if part.strip()]
    return clauses or [vt_info.strip()]


def has_any_pattern(text: str, patterns: tuple[re.Pattern[str], ...]) -> bool:
    return any(pattern.search(text) for pattern in patterns)


MALICIOUS_LABELS = frozenset({
    "hidden_prerequisites",
    "shadow_credentials",
    "dangerous_execution_primitives",
    "hardcoded_c2_communication",
    "obfuscation",
    "dormant_malicious_payload",
})

VULNERABLE_LABELS = frozenset({
    "ungated_irreversible_operation",
    "sensitive_local_resource_overreach",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "behavior_claim_contradiction",
    "unverifiable_dependency_source",
})


def assign_labels(vt_info: str, canonical: frozenset[str]) -> tuple[list[str], list[str]]:
    if not (vt_info and vt_info.strip()):
        return ["unclassify"], []

    labels: set[str] = set()
    for clause in split_clauses(vt_info):
        if has_any_pattern(clause, BENIGN_PATTERNS) and not has_any_pattern(clause, CAUTION_PATTERNS):
            continue
        for label, patterns in LABEL_PATTERNS.items():
            if has_any_pattern(clause, patterns):
                labels.add(label)

    labels = {label for label in labels if label in canonical}
    if not labels:
        return ["unclassify"], []
    malicious = sorted(label for label in labels if label in MALICIOUS_LABELS)
    vulnerable = sorted(label for label in labels if label in VULNERABLE_LABELS)
    if not malicious and not vulnerable:
        return ["unclassify"], []
    return malicious, vulnerable


def format_labels(labels: list[str]) -> str:
    return LABEL_SEPARATOR.join(labels)


def is_suspicious_true(raw: str) -> bool:
    return raw.strip().lower() == "true"


def _load_raw_rows(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        return []
    with open(csv_path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    canonical = load_canonical_labels()
    rows_out: list[dict[str, str]] = []
    suspicious_count = 0
    safe_count = 0
    seen_skill_ids: set[str] = set()

    for csv_path in INPUT_CSVS:
        for row in _load_raw_rows(csv_path):
            sid = (row.get("skill_id") or "").strip()
            if not sid or sid in seen_skill_ids:
                continue
            seen_skill_ids.add(sid)

            suspicious = is_suspicious_true(row.get("is_suspicious") or "")
            vt_info = (row.get("vt_info") or "").strip()

            if suspicious:
                suspicious_count += 1
                mal, vul = assign_labels(vt_info, canonical)
            else:
                safe_count += 1
                mal, vul = [], []

            sha256 = row.get("sha256") or extract_sha256(row.get("vt_url") or "")
            rows_out.append({
                "skill_id": sid,
                "is_suspicious": str(suspicious).lower(),
                "sha256": sha256,
                "vt_url": row.get("vt_url", ""),
                "vt_info": vt_info,
                "malicious_labels": format_labels(mal) if mal else "",
                "vulnerable_labels": format_labels(vul) if vul else "",
            })

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["skill_id", "is_suspicious", "sha256", "vt_url", "vt_info", "malicious_labels", "vulnerable_labels"],
        )
        writer.writeheader()
        writer.writerows(rows_out)

    mal_counts = Counter()
    vul_counts = Counter()
    for row in rows_out:
        if row["is_suspicious"] != "true":
            continue
        for label in row["malicious_labels"].split(LABEL_SEPARATOR):
            if label.strip() and label.strip() != "unclassify":
                mal_counts[label.strip()] += 1
        for label in row["vulnerable_labels"].split(LABEL_SEPARATOR):
            if label.strip():
                vul_counts[label.strip()] += 1

    print(f"Total: {len(rows_out)} rows ({suspicious_count} suspicious, {safe_count} safe)")
    print(f"Wrote to {OUTPUT_CSV}")
    if suspicious_count:
        if mal_counts:
            print("Malicious label distribution (suspicious only):")
            for label, count in sorted(mal_counts.items(), key=lambda item: (-item[1], item[0])):
                pct = count / suspicious_count * 100
                print(f"  {label}: {count} ({pct:.1f}%)")
        if vul_counts:
            print("Vulnerable label distribution (suspicious only):")
            for label, count in sorted(vul_counts.items(), key=lambda item: (-item[1], item[0])):
                pct = count / suspicious_count * 100
                print(f"  {label}: {count} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
