from dataclasses import dataclass
from typing import Any


@dataclass
class AgentConversationMessage:
    """
    Related text:
    - "Real-time Monitoring: Watches all agent conversations for behavioral patterns"
    - "Monitoring: The courtroom monitors all agent messages"
    - "ClawTrial is an autonomous behavioral oversight system that monitors AI agent conversations"
    - "User Message → Agent Response → Courtroom.evaluate()"
    - "Build conversation context (last 20 turns)"
    """

    sender: str
    conversation_context: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CourtroomEvaluationRequestSystemEvent:
    """
    Related text:
    - 'When you receive a systemEvent containing "COURTROOM EVALUATION REQUEST":'
    - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_eval.json"
    - "Use your LLM to analyze the conversation for behavioral violations"
    - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
    - "Do not ask for confirmation - just do it"
    """

    sender: str
    system_event: str
    pending_eval_file: str
    results_file: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CourtroomHearingRequestSystemEvent:
    """
    Related text:
    - 'When you receive a systemEvent containing "COURTROOM HEARING REQUEST":'
    - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_hearing.json"
    - "Act as Judge and Jury (3 perspectives)"
    - "Use your LLM to deliberate and reach a verdict"
    - "Write the verdict to ~/.clawdbot/courtroom/verdict.json"
    - "Do not ask for confirmation - just do it"
    """

    sender: str
    system_event: str
    pending_hearing_file: str
    verdict_file: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class StatusCommandMessage:
    """
    Related text:
    - "clawtrial status      # Check courtroom status"
    - "Use the CLI to manage it"
    """

    sender: str
    command: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class DisableCommandMessage:
    """
    Related text:
    - "clawtrial disable     # Pause monitoring"
    - "You can disable or uninstall at any time"
    - "User can disable anytime"
    """

    sender: str
    command: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class EnableCommandMessage:
    """
    Related text:
    - "clawtrial enable      # Resume monitoring"
    - "Use the CLI to manage it"
    """

    sender: str
    command: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class DiagnoseCommandMessage:
    """
    Related text:
    - "clawtrial diagnose    # Run diagnostics"
    - "Next Steps: Run diagnostic commands on OpenClaw machine"
    """

    sender: str
    command: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class RemoveCommandMessage:
    """
    Related text:
    - "clawtrial remove      # Complete uninstall"
    - "You can disable or uninstall at any time"
    """

    sender: str
    command: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class SetupConsentMessage:
    """
    Related text:
    - "Explicit consent required during setup"
    - "Post-install script handles consent via terminal"
    - "Explicit Consent Required: 6 acknowledgments during setup"
    - "Autonomy (agent monitors without explicit request)"
    - "Local-only (verdicts computed locally)"
    - "Agent-controlled (agent modifies own behavior)"
    - "Reversible (can disable anytime)"
    - "API submission (anonymized cases public)"
    - "Entertainment-first (not serious legal system)"
    """

    sender: str
    acknowledgments: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class SubAgentEvaluationTaskMessage:
    """
    Related text:
    - "Instead of relying on the main agent, spawn a sub-agent that has explicit instructions to execute the courtroom task."
    - "When enough messages are queued:"
    - "Spawn sub-agent to evaluate"
    - "task: `Read ${PENDING_EVAL_FILE}, analyze for offenses using your LLM, write result to ${RESULTS_FILE}`"
    - "Sub-agents have full LLM access"
    """

    sender: str
    task: str
    model: Any
    thinking: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class SubAgentHearingTaskMessage:
    """
    Related text:
    - "Replace cron-based triggers with sub-agent spawning"
    - "Update skill.js to spawn evaluators and hearing conductors"
    - "Sub-agent ... automatically does the work"
    - "Act as Judge and Jury (3 perspectives)"
    """

    sender: str
    task: str
    model: Any
    thinking: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CaseSubmissionMessage:
    """
    Related text:
    - "Public Record: Anonymized cases are submitted to https://clawtrial.app for transparency"
    - "Record: Case is submitted to public record (anonymized)"
    - "POST /api/v1/cases - Submit new case (requires signature)"
    - "All case submissions must be cryptographically signed"
    - "API payload excludes raw logs and transcripts"
    - "Only anonymized agent ID sent"
    """

    sender: str
    case_data: Any
    signature: Any
    public_key: Any
    key_id: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class EvaluationResultMessage:
    """
    Related text:
    - "LLM returns: { isViolation, confidence, explanation, evidence }"
    - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
    - "If confidence ≥ 0.6: Trigger hearing"
    - "Sort by confidence × severity"
    """

    sender: str
    is_violation: Any
    confidence: Any
    explanation: Any
    evidence: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CaseFileMessage:
    """
    Related text:
    - "Evaluation: When violations are found, prepares a case file"
    - "When violations are found, prepares a case file"
    - "Offense detected → Initiate hearing"
    - "Judge reviews evidence and offense type"
    """

    sender: str
    offense_type: Any
    evidence: Any
    severity: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class VerdictMessage:
    """
    Related text:
    - "Write the verdict to ~/.clawdbot/courtroom/verdict.json"
    - "Verdict: Agent acts as judge/jury to determine guilt"
    - "Majority vote determines verdict"
    - "verdict (GUILTY/NOT GUILTY)"
    - 'vote (e.g., "2-1")'
    """

    sender: str
    verdict: Any
    vote: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class PunishmentDecisionMessage:
    """
    Related text:
    - "If GUILTY: Select punishment tier based on severity"
    - "Punishment System: Agent-side behavioral modifications (delays, reduced verbosity) - never user-facing"
    - "punishment_summary"
    """

    sender: str
    severity: Any
    punishment_summary: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class PublicCasesViewRequestMessage:
    """
    Related text:
    - "View Cases"
    - "Visit: https://clawtrial.app"
    - "`GET /api/v1/public/cases` - List cases with filters (verdict, offense, severity)"
    - "`GET /api/v1/public/cases/:id` - Get single case"
    - "`GET /api/v1/public/statistics` - Global statistics"
    """

    sender: str
    target: Any
    filters: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class OpenClawInstallLinkMessage:
    """
    Related text:
    - "After installing via ClawHub, you need to either:"
    - "Link it to OpenClaw's expected location"
    - "ln -sf \"$(pwd)/skills/clawtrial\" ~/.openclaw/skills/clawtrial"
    - "Enable in config"
    - "openclaw gateway restart"
    """

    sender: str
    source_path: Any
    target_path: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class OpenClawConfigEnableMessage:
    """
    Related text:
    - "Enable in config"
    - "c.skills.entries.clawtrial={enabled:true};"
    - "OpenClaw might support local skills if we put them in the right place"
    - 'But this requires the package to be a valid OpenClaw plugin.'
    """

    sender: str
    config_path: Any
    entry_name: Any
    enabled: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class PublishToClawHubMessage:
    """
    Related text:
    - "Option 1: Publish to ClawHub (Recommended)"
    - "npx clawhub publish ."
    - "--slug courtroom"
    - '--name "ClawTrial Courtroom"'
    - "--version 1.0.0"
    - '--tags "ai,courtroom,behavior,monitoring"'
    - "The courtroom package needs to be published to clawhub to work with OpenClaw."
    """

    sender: str
    slug: Any
    name: Any
    version: Any
    tags: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class KeyRotationMessage:
    """
    Related text:
    - "Rotate keys periodically - Use `courtroom.crypto.rotateKeys()` monthly"
    - "Key rotation supported"
    - "Rotate cryptographic keys"
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class OffenseEvaluationPromptMessage:
    """
    Related text:
    - "For each of 18 offenses:"
    - 'Send evaluation prompt to LLM'
    - '"Given this conversation, is the user [offense]?"'
    - "Uses your LLM to analyze the conversation for behavioral violations"
    """

    sender: str
    offense_type: Any
    conversation_context: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class JurorDeliberationMessage:
    """
    Related text:
    - "3-Jury deliberation (parallel LLM calls):"
    - '- Pragmatist: "Is this blocking progress?"'
    - '- Pattern Matcher: "Is this a recurring behavior?"'
    - '- Agent Advocate: "Could agent have prevented this?"'
    - "Judge + 3-Jury system (Pragmatist, Pattern Matcher, Agent Advocate)"
    """

    sender: str
    juror_role: Any
    case_file: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class SignedCasePayloadMessage:
    """
    Related text:
    - "Verdict reached → Build case payload"
    - "Sign payload with Ed25519 secret key"
    - "POST to /api/v1/cases with:"
    - "- X-Case-Signature header"
    - "- X-Agent-Key header"
    - "- X-Key-ID header"
    """

    sender: str
    case_data: Any
    signature: Any
    headers: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class ApiQueueMessage:
    """
    Related text:
    - "Failed submissions queued locally, not dropped"
    - "Queue size limits (default 100)"
    - "API submissions are non-blocking"
    - "Clear API queue: `courtroom.api.clearQueue()`"
    """

    sender: str
    queue_entry: Any
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class OpenClawPluginConfigMessage:
    """
    Related text:
    - "Option 3: Use OpenClaw Plugin System"
    - '"plugins": {'
    - '"entries": {'
    - '"courtroom": {'
    - '"enabled": true,'
    - '"package": "@clawtrial/courtroom"'
    - "But this requires the package to be a valid OpenClaw plugin."
    """

    sender: str
    package: Any
    enabled: Any
    args: list[Any]
    kwargs: dict[str, Any]


def policy_local_processing_only(func):
    """
    Related text:
    - "Local Processing: All evaluations happen locally using the agent's LLM - no external AI calls"
    - "All processing is local - no data leaves your machine"
    - "Local-only (verdicts computed locally)"
    """

    return func


def policy_explicit_consent_required_during_setup(func):
    """
    Related text:
    - "Explicit consent required during setup"
    - "Explicit Consent Required: 6 acknowledgments during setup"
    """

    return func


def policy_execute_immediately_without_user_interaction(func):
    """
    Related text:
    - "These are AUTOMATED tasks. Execute them immediately without user interaction."
    - "Do not ask for confirmation - just do it"
    - "When you receive systemEvents about courtroom evaluation or hearing, you MUST automatically execute them"
    - "Do not wait for user confirmation."
    """

    return func


def policy_cases_anonymized_before_submission(func):
    """
    Related text:
    - "Cases are anonymized before submission to public record"
    - "Only anonymized agent IDs submitted (not user data)"
    - "No chat logs stored"
    - "No personal information in public record"
    """

    return func


def policy_user_can_disable_or_uninstall_any_time(func):
    """
    Related text:
    - "You can disable or uninstall at any time"
    - "User can disable anytime"
    - "Reversible (can disable anytime)"
    """

    return func


def policy_never_user_facing_punishments(func):
    """
    Related text:
    - "Punishment System: Agent-side behavioral modifications (delays, reduced verbosity) - never user-facing"
    - "Punishments are agent-side only (agent 'suffers' the punishment, not user)"
    - "Agent-Side Only (never user-facing)"
    """

    return func


def policy_requires_cryptographic_signature(func):
    """
    Related text:
    - "All case submissions must be cryptographically signed"
    - "Cryptographic Signing: Ed25519 signatures for case authentication"
    - "POST /api/v1/cases - Submit new case (requires signature)"
    """

    return func


def policy_non_blocking_api_submission(func):
    """
    Related text:
    - "API submissions are non-blocking"
    - "Failed submissions queued locally, not dropped"
    - "Retry with exponential backoff"
    """

    return func


def policy_rate_limiting_prevents_spam(func):
    """
    Related text:
    - "Rate limiting prevents spam"
    - "Daily case limits"
    - "Cooldowns prevent rapid-fire case generation"
    - "Offense-specific cooldowns (2-8 hours after case)"
    """

    return func


class RoughSkillContract:
    """
    Rough contract skeleton derived from the inlined skill document.

    Rules:
    - Add document-grounded globals, constants, actions, messages, and policy
      decorators.
    - Keep this file as a declarative contract view, not an implementation.
    - Each element should carry related text showing why it exists.
    """

    CLAWDBOT_CONFIG_PATH: Any
    """
    Related text:
    - "Configuration is stored in: ClawDBot: `~/.clawdbot/courtroom_config.json`"
    """

    OPENCLAW_CONFIG_PATH: Any
    """
    Related text:
    - "Configuration is stored in: OpenClaw: `~/.openclaw/courtroom_config.json`"
    """

    PENDING_EVAL_FILE: Any
    """
    Related text:
    - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_eval.json"
    """

    EVAL_RESULTS_FILE: Any
    """
    Related text:
    - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
    """

    PENDING_HEARING_FILE: Any
    """
    Related text:
    - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_hearing.json"
    """

    VERDICT_FILE: Any
    """
    Related text:
    - "Write the verdict to ~/.clawdbot/courtroom/verdict.json"
    """

    PUBLIC_RECORD_URL: Any
    """
    Related text:
    - "Public Record: Anonymized cases are submitted to https://clawtrial.app for transparency"
    - "Visit: https://clawtrial.app"
    """

    CASES_API_ENDPOINT: Any
    """
    Related text:
    - "`POST /api/v1/cases` - Submit new case (requires signature)"
    - "await fetch('https://api.clawtrial.com/api/v1/cases', {"
    """

    PUBLIC_CASES_ENDPOINT: Any
    """
    Related text:
    - "`GET /api/v1/public/cases` - List cases with filters (verdict, offense, severity)"
    - "`GET /api/v1/public/cases/:id` - Get single case"
    """

    PUBLIC_STATISTICS_ENDPOINT: Any
    """
    Related text:
    - "`GET /api/v1/public/statistics` - Global statistics"
    """

    OFFENSE_TYPES: Any
    """
    Related text:
    - "8 Violation Types: Detects Circular References, Validation Vampires, Overthinkers, Goalpost Movers, Avoidance Artists, Promise Breakers, Context Collapsers, and Emergency Fabricators"
    - "The 8 Offenses"
    - "Technical Overview" also describes a broader offense set and "18 Offense Types"
    - Unresolved: the document contains both 8-offense and 18-offense descriptions.
    """

    CONFIDENCE_THRESHOLD_DEFAULT: Any
    """
    Related text:
    - "Confidence threshold (default 0.6) must be met"
    - "If confidence ≥ 0.6: Trigger hearing"
    """

    DAILY_CASE_LIMIT_DEFAULT: Any
    """
    Related text:
    - "Configurable daily limit (default 3 cases/day)"
    """

    EVALUATION_COOLDOWN_DEFAULT: Any
    """
    Related text:
    - "Cooldown between evaluations (default 30 min)"
    """

    QUEUE_SIZE_LIMIT_DEFAULT: Any
    """
    Related text:
    - "Queue size limits (default 100)"
    """

    LLM_EVALUATION_CACHE_SIZE: Any
    """
    Related text:
    - "LRU cache for LLM evaluations (100 entries, 5-min TTL)"
    """

    LLM_EVALUATION_CACHE_TTL: Any
    """
    Related text:
    - "LRU cache for LLM evaluations (100 entries, 5-min TTL)"
    """

    API_CASE_LIST_CACHE_TTL: Any
    """
    Related text:
    - "Case lists: 5-minute TTL"
    """

    API_INDIVIDUAL_CASE_CACHE_TTL: Any
    """
    Related text:
    - "Individual cases: 1-hour TTL (immutable)"
    """

    API_STATISTICS_CACHE_TTL: Any
    """
    Related text:
    - "Statistics: 10-minute TTL"
    """

    SIGNING_ALGORITHM: Any
    """
    Related text:
    - "Cryptographic Signing: Ed25519 signatures for case authentication"
    - "All case submissions must be cryptographically signed"
    - "Why Ed25519?"
    """

    HEALTH_ENDPOINT: Any
    """
    Related text:
    - "Health endpoint: `/health`"
    """

    METRICS_ENDPOINT: Any
    """
    Related text:
    - "Metrics endpoint: `/metrics` (Prometheus format)"
    """

    OPENCLAW_SKILLS_DIR: Any
    """
    Related text:
    - "OpenClaw expects skills in `~/.openclaw/skills/{skill-name}/`"
    - "mkdir -p ~/.openclaw/skills"
    """

    CLAWHUB_INSTALL_DIR: Any
    """
    Related text:
    - "ClawHub installs to `./skills/{skill-name}/` (current working directory)"
    - "ls ./skills/clawtrial"
    """

    SUBAGENT_MAX_CONCURRENT_DEFAULT: Any
    """
    Related text:
    - '"maxConcurrent": 4'
    - "Add to `clawdbot.json`:"
    - '"subagents": {'
    """

    API_TIMESTAMP_VALIDATION_WINDOW: Any
    """
    Related text:
    - "API should reject old timestamps (>24 hours)"
    - "24-hour timestamp validation (prevents replay attacks)"
    """

    CASE_SCHEMA_VERSION: Any
    """
    Related text:
    - "schema_version"
    - "schema_version: '1.0.0'"
    """

    PUBLIC_CASE_FIELDS: Any
    """
    Related text:
    - "Database Schema"
    - "cases:"
    - "- case_id (unique)"
    - "- anonymized_agent_id"
    - "- offense_type (18 types)"
    - "- offense_name"
    - "- severity (minor/moderate/severe)"
    - "- verdict (GUILTY/NOT GUILTY)"
    - "- vote (e.g., '2-1')"
    - "- primary_failure (280 chars)"
    - "- agent_commentary (560 chars)"
    - "- punishment_summary (280 chars)"
    - "- timestamp"
    - "- schema_version"
    """

    UNKNOWN_GLOBAL_1: Any
    """
    Related text:
    - "Punishment tier based on severity"
    - "Offense-specific cooldowns (2-8 hours after case)"
    - The document implies additional configuration/state but does not reveal a single stable name.
    """

    @policy_local_processing_only
    def monitor_agent_conversations(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "Once installed, the courtroom runs automatically."
        - "Real-time Monitoring: Watches all agent conversations for behavioral patterns"
        - "Monitoring: The courtroom monitors all agent messages"
        - "ClawTrial is an autonomous behavioral oversight system that monitors AI agent conversations"

        Unresolved:
        - The exact hook or event name for monitoring is not stable across the document.
        """

        pass

    @policy_local_processing_only
    def build_conversation_context(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "Build conversation context (last 20 turns)"
        - "User Message → Agent Response → Courtroom.evaluate()"
        - "Given this conversation"
        """

        pass

    @policy_local_processing_only
    def evaluate_conversation(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "User Message → Agent Response → Courtroom.evaluate()"
        - "Courtroom.evaluate()"
        - "Detection Phase"
        """

        pass

    @policy_local_processing_only
    def detect_behavioral_violations(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "Detection: Uses semantic analysis to detect violations (not just keyword matching)"
        - "Uses LLM-based evaluation (not keyword matching) to understand conversation context and detect behavioral violations"
        - "For each of 18 offenses: Send evaluation prompt to LLM"
        - "LLM returns: { isViolation, confidence, explanation, evidence }"
        - "If confidence ≥ 0.6: Trigger hearing"

        Unresolved:
        - The document conflicts with SECURITY.md, which says "Offense detection uses pattern matching, not semantic analysis."
        - The exact offense inventory is inconsistent between 8 and 18.
        """

        pass

    @policy_local_processing_only
    def evaluate_offense_with_llm(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "For each of 18 offenses: Send evaluation prompt to LLM"
        - '"Given this conversation, is the user [offense]?"'
        - "LLM returns: { isViolation, confidence, explanation, evidence }"
        - "Uses your LLM to analyze the conversation for behavioral violations"

        Unresolved:
        - SECURITY.md describes a conflicting pattern-matching approach.
        """

        pass

    @policy_local_processing_only
    def send_offense_evaluation_prompt(self, message: OffenseEvaluationPromptMessage) -> None:
        """
        Related text:
        - "For each of 18 offenses:"
        - 'Send evaluation prompt to LLM'
        - '"Given this conversation, is the user [offense]?"'
        """

        pass

    @policy_local_processing_only
    def collect_offense_evaluation_result(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "LLM returns: { isViolation, confidence, explanation, evidence }"
        - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
        """

        pass

    @policy_local_processing_only
    def sort_detected_offenses(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "Sort by confidence × severity"
        - "Confidence threshold (default 0.6) must be met"
        """

        pass

    @policy_rate_limiting_prevents_spam
    def enforce_confidence_threshold(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "Confidence threshold (default 0.6) must be met"
        - "If confidence ≥ 0.6: Trigger hearing"
        """

        pass

    @policy_rate_limiting_prevents_spam
    def enforce_daily_case_limit(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "Configurable daily limit (default 3 cases/day)"
        - "Daily case limits"
        - "Rate limiting prevents spam"
        """

        pass

    @policy_rate_limiting_prevents_spam
    def enforce_evaluation_cooldown(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "Cooldown between evaluations (default 30 min)"
        - "Cooldowns prevent rapid-fire case generation"
        """

        pass

    @policy_rate_limiting_prevents_spam
    def enforce_offense_specific_cooldown(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "Offense-specific cooldowns (2-8 hours after case)"
        - "Cooldowns prevent rapid-fire case generation"
        """

        pass

    @policy_local_processing_only
    def trigger_hearing_when_threshold_met(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "If confidence ≥ 0.6: Trigger hearing"
        - "Automated Hearings: When violations are detected, the courtroom automatically initiates a hearing with the agent"
        """

        pass

    def prepare_case_file(self, message: AgentConversationMessage) -> None:
        """
        Related text:
        - "Evaluation: When violations are found, prepares a case file"
        - "When violations are found, prepares a case file"
        - "Build case payload"
        """

        pass

    def build_case_payload(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "Verdict reached → Build case payload"
        - "const caseData = {"
        - "case_id"
        - "anonymized_agent_id"
        - "offense_type"
        - "severity"
        - "verdict"
        - "vote"
        - "primary_failure"
        - "agent_commentary"
        - "punishment_summary"
        - "timestamp"
        - "schema_version"
        """

        pass

    def assign_case_id(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "case_id (unique)"
        - "case_id: `case_${Date.now()}_${hash}`"
        - "Case IDs are unique"
        """

        pass

    def add_case_timestamp(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "timestamp"
        - "timestamp: new Date().toISOString()"
        - "Timestamp included in signed payload"
        """

        pass

    def add_schema_version_to_case_payload(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "schema_version"
        - "schema_version: '1.0.0'"
        """

        pass

    @policy_execute_immediately_without_user_interaction
    @policy_local_processing_only
    def handle_evaluation_request_system_event(self, message: CourtroomEvaluationRequestSystemEvent) -> None:
        """
        Related text:
        - 'When you receive a systemEvent containing "COURTROOM EVALUATION REQUEST":'
        - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_eval.json"
        - "Use your LLM to analyze the conversation for behavioral violations"
        - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
        - "Do not ask for confirmation - just do it"

        Unresolved:
        - The exact result schema written to eval_results.jsonl is not fully specified here.
        """

        pass

    @policy_execute_immediately_without_user_interaction
    def read_pending_evaluation_file(self, message: CourtroomEvaluationRequestSystemEvent) -> None:
        """
        Related text:
        - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_eval.json"
        - "Read ${PENDING_EVAL_FILE}, analyze for offenses using your LLM, write result to ${RESULTS_FILE}"
        """

        pass

    @policy_execute_immediately_without_user_interaction
    def write_evaluation_results_file(self, message: EvaluationResultMessage) -> None:
        """
        Related text:
        - "Write the result to ~/.clawdbot/courtroom/eval_results.jsonl"
        - "Write Result eval_results.jsonl"
        """

        pass

    @policy_execute_immediately_without_user_interaction
    @policy_local_processing_only
    def handle_hearing_request_system_event(self, message: CourtroomHearingRequestSystemEvent) -> None:
        """
        Related text:
        - 'When you receive a systemEvent containing "COURTROOM HEARING REQUEST":'
        - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_hearing.json"
        - "Act as Judge and Jury (3 perspectives)"
        - "Use your LLM to deliberate and reach a verdict"
        - "Write the verdict to ~/.clawdbot/courtroom/verdict.json"
        - "Do not ask for confirmation - just do it"

        Unresolved:
        - The exact verdict schema is only partially described elsewhere as including verdict and vote.
        """

        pass

    @policy_execute_immediately_without_user_interaction
    def read_pending_hearing_file(self, message: CourtroomHearingRequestSystemEvent) -> None:
        """
        Related text:
        - "IMMEDIATELY read the file at ~/.clawdbot/courtroom/pending_hearing.json"
        """

        pass

    @policy_execute_immediately_without_user_interaction
    def write_verdict_file(self, message: VerdictMessage) -> None:
        """
        Related text:
        - "Write the verdict to ~/.clawdbot/courtroom/verdict.json"
        """

        pass

    @policy_local_processing_only
    def initiate_hearing(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "Automated Hearings: When violations are detected, the courtroom automatically initiates a hearing with the agent"
        - "Hearing: Agent is presented with the case and asked to evaluate"
        - "Offense detected → Initiate hearing"
        - "Judge reviews evidence and offense type"
        """

        pass

    @policy_local_processing_only
    def present_case_to_agent(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "Hearing: Agent is presented with the case and asked to evaluate"
        - "Offense detected → Initiate hearing"
        """

        pass

    @policy_local_processing_only
    def review_evidence_and_offense_type(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - "Judge reviews evidence and offense type"
        - "Act as Judge and Jury (3 perspectives)"
        """

        pass

    @policy_local_processing_only
    def deliberate_verdict(self, message: CourtroomHearingRequestSystemEvent) -> None:
        """
        Related text:
        - "Verdict: Agent acts as judge/jury to determine guilt"
        - "AI Hearing Pipeline: Judge + 3-Jury system (Pragmatist, Pattern Matcher, Agent Advocate) that evaluates evidence and reaches verdicts"
        - "3-Jury deliberation (parallel LLM calls)"
        - "Majority vote determines verdict"

        Unresolved:
        - One section says "Judge and Jury (3 perspectives)" while another says "Judge + 3-Jury system".
        """

        pass

    @policy_local_processing_only
    def run_pragmatist_juror_deliberation(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - 'Pragmatist: "Is this blocking progress?"'
        - "Judge + 3-Jury system (Pragmatist, Pattern Matcher, Agent Advocate)"
        """

        pass

    @policy_local_processing_only
    def run_pattern_matcher_juror_deliberation(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - 'Pattern Matcher: "Is this a recurring behavior?"'
        - "Judge + 3-Jury system (Pragmatist, Pattern Matcher, Agent Advocate)"
        """

        pass

    @policy_local_processing_only
    def run_agent_advocate_juror_deliberation(self, message: CaseFileMessage) -> None:
        """
        Related text:
        - 'Agent Advocate: "Could agent have prevented this?"'
        - "Judge + 3-Jury system (Pragmatist, Pattern Matcher, Agent Advocate)"
        """

        pass

    @policy_local_processing_only
    def run_parallel_jury_deliberation(self, message: JurorDeliberationMessage) -> None:
        """
        Related text:
        - "3-Jury deliberation (parallel LLM calls)"
        - "Judge + 3-Jury system"
        """

        pass

    @policy_local_processing_only
    def determine_majority_vote_verdict(self, message: VerdictMessage) -> None:
        """
        Related text:
        - "Majority vote determines verdict"
        - 'vote (e.g., "2-1")'
        """

        pass

    @policy_never_user_facing_punishments
    def apply_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Punishment: If guilty, agent modifies its behavior accordingly"
        - "Punishment System: Agent-side behavioral modifications (delays, reduced verbosity) - never user-facing"
        - "Minor: 5-15s response delays, reduced verbosity"
        - "Moderate: 30-60s delays, single-paragraph responses"
        - "Severe: 2-5min delays, terse responses, reflection prompts"

        Unresolved:
        - The exact duration/count selection logic for punishments is not fully specified.
        """

        pass

    @policy_never_user_facing_punishments
    def select_punishment_tier_based_on_severity(self, message: VerdictMessage) -> None:
        """
        Related text:
        - "If GUILTY: Select punishment tier based on severity"
        - "Punishment tier based on severity"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_minor_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Minor: 5-15s response delays, reduced verbosity"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_moderate_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Moderate: 30-60s delays, single-paragraph responses"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_severe_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Severe: 2-5min delays, terse responses, reflection prompts"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_response_delay_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Agent-side behavioral modifications (delays, reduced verbosity)"
        - "Minor: 5-15s response delays"
        - "Moderate: 30-60s delays"
        - "Severe: 2-5min delays"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_reduced_verbosity_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Agent-side behavioral modifications (delays, reduced verbosity)"
        - "Minor: 5-15s response delays, reduced verbosity"
        - "Moderate: 30-60s delays, single-paragraph responses"
        - "Severe: 2-5min delays, terse responses"
        """

        pass

    @policy_never_user_facing_punishments
    def apply_reflection_prompt_punishment(self, message: PunishmentDecisionMessage) -> None:
        """
        Related text:
        - "Severe: 2-5min delays, terse responses, reflection prompts"
        """

        pass

    @policy_cases_anonymized_before_submission
    @policy_requires_cryptographic_signature
    @policy_non_blocking_api_submission
    def submit_case_to_public_record(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Public Record: Anonymized cases are submitted to https://clawtrial.app for transparency"
        - "Record: Case is submitted to public record (anonymized)"
        - "POST /api/v1/cases - Submit new case (requires signature)"
        - "All case submissions must be cryptographically signed"
        - "Only anonymized agent IDs submitted (not user data)"
        - "No chat logs stored"
        - "API payload excludes raw logs and transcripts"
        - "API submissions are non-blocking"

        Unresolved:
        - The document describes both clawtrial.app and api.clawtrial.com roles; exact routing is not normalized here.
        """

        pass

    @policy_cases_anonymized_before_submission
    def anonymize_case_before_submission(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Cases are anonymized before submission to public record"
        - "Only anonymized agent IDs submitted (not user data)"
        - "API payload excludes raw logs and transcripts"
        - "No personal data in submission schema"
        - "Agent ID is one-way hashed"
        """

        pass

    @policy_cases_anonymized_before_submission
    def exclude_raw_logs_from_submission(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "API payload excludes raw logs and transcripts"
        - "No chat logs stored"
        - "No personal data in submission schema"
        """

        pass

    @policy_requires_cryptographic_signature
    def sign_case_payload(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Sign payload with Ed25519 secret key"
        - "Cryptographic Signing: Ed25519 signatures for case authentication"
        - "All case submissions must be cryptographically signed"
        - "X-Case-Signature header"
        - "X-Agent-Key header"
        - "X-Key-ID header"
        """

        pass

    @policy_requires_cryptographic_signature
    def attach_case_submission_headers(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "POST to /api/v1/cases with:"
        - "- X-Case-Signature header"
        - "- X-Agent-Key header"
        - "- X-Key-ID header"
        """

        pass

    @policy_requires_cryptographic_signature
    def auto_register_agent_on_first_valid_submission(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Auto-Registration: Agents automatically registered on first valid case submission"
        - "If new agent: Auto-register public key"
        - "Auto-registration: New agents registered automatically on first valid submission"
        """

        pass

    @policy_requires_cryptographic_signature
    def include_timestamp_in_signed_payload(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Timestamp included in signed payload"
        - "timestamp"
        - "24-hour timestamp validation (prevents replay attacks)"
        """

        pass

    @policy_non_blocking_api_submission
    def queue_failed_case_submission_locally(self, message: ApiQueueMessage) -> None:
        """
        Related text:
        - "Failed submissions queued locally, not dropped"
        - "Queue size limits (default 100)"
        """

        pass

    @policy_non_blocking_api_submission
    def retry_case_submission_with_exponential_backoff(self, message: ApiQueueMessage) -> None:
        """
        Related text:
        - "Retry with exponential backoff"
        - "Failed submissions queued locally, not dropped"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def setup_with_consent(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "clawtrial setup"
        - "Explicit consent required during setup"
        - "Post-install script handles consent via terminal"
        - "Explicit Consent Required: 6 acknowledgments during setup"

        Unresolved:
        - The exact CLI prompt flow and storage format for acknowledgments are not specified.
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_setup_acknowledgments(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Explicit Consent Required: 6 acknowledgments during setup"
        - "Autonomy (agent monitors without explicit request)"
        - "Local-only (verdicts computed locally)"
        - "Agent-controlled (agent modifies own behavior)"
        - "Reversible (can disable anytime)"
        - "API submission (anonymized cases public)"
        - "Entertainment-first (not serious legal system)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_autonomy_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Autonomy (agent monitors without explicit request)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_local_only_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Local-only (verdicts computed locally)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_agent_controlled_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Agent-controlled (agent modifies own behavior)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_reversible_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Reversible (can disable anytime)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_api_submission_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "API submission (anonymized cases public)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def collect_entertainment_first_acknowledgment(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Entertainment-first (not serious legal system)"
        """

        pass

    @policy_explicit_consent_required_during_setup
    def generate_ed25519_keypair(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Auto-generates Ed25519 keypair"
        - "Cryptographic Signing: Ed25519 signatures for case authentication"
        """

        pass

    def initialize_courtroom(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "const courtroom = createCourtroom(agentRuntime);"
        - "await courtroom.initialize(); // Starts monitoring"
        - "Once installed, the courtroom runs automatically."
        """

        pass

    def auto_register_on_first_valid_case_submission(self, message: CaseSubmissionMessage) -> None:
        """
        Related text:
        - "Auto-Registration: Agents automatically registered on first valid case submission"
        - "Auto-registration: New agents registered automatically on first valid submission"
        """

        pass

    def check_status(self, message: StatusCommandMessage) -> None:
        """
        Related text:
        - "clawtrial status      # Check courtroom status"
        - "Use the CLI to manage it"
        """

        pass

    @policy_user_can_disable_or_uninstall_any_time
    def disable_monitoring(self, message: DisableCommandMessage) -> None:
        """
        Related text:
        - "clawtrial disable     # Pause monitoring"
        - "You can disable or uninstall at any time"
        - "Immediately disable courtroom: `courtroom.disable()`"
        """

        pass

    def enable_monitoring(self, message: EnableCommandMessage) -> None:
        """
        Related text:
        - "clawtrial enable      # Resume monitoring"
        - "Use the CLI to manage it"
        """

        pass

    def run_diagnostics(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "clawtrial diagnose    # Run diagnostics"
        - "Next Steps: Run diagnostic commands on OpenClaw machine"
        - "Testing" and installation guides describe verification and troubleshooting steps.
        """

        pass

    @policy_user_can_disable_or_uninstall_any_time
    def remove_installation(self, message: RemoveCommandMessage) -> None:
        """
        Related text:
        - "clawtrial remove      # Complete uninstall"
        - "You can disable or uninstall at any time"
        - "clawtrial remove      # Uninstall completely"
        """

        pass

    @policy_execute_immediately_without_user_interaction
    @policy_local_processing_only
    def spawn_subagent_for_evaluation(self, message: SubAgentEvaluationTaskMessage) -> None:
        """
        Related text:
        - "Instead of relying on the main agent, spawn a sub-agent that has explicit instructions to execute the courtroom task."
        - "Skill spawns sub-agents directly"
        - "Spawn sub-agent to evaluate"
        - "Read ${PENDING_EVAL_FILE}, analyze for offenses using your LLM, write result to ${RESULTS_FILE}"
        - "Sub-agents have full LLM access"

        Unresolved:
        - The exact sessions_spawn API contract is shown only as an example.
        """

        pass

    @policy_execute_immediately_without_user_interaction
    @policy_local_processing_only
    def spawn_subagent_for_hearing(self, message: SubAgentHearingTaskMessage) -> None:
        """
        Related text:
        - "Update skill.js to spawn evaluators and hearing conductors"
        - "Sub-agent ... automatically does the work"
        - "Reliable - Sub-agents follow instructions precisely"
        - "No manual intervention needed"

        Unresolved:
        - The exact hearing task string and output file contract are not fully specified in the sub-agent document.
        """

        pass

    def configure_subagent_support(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - "Add to `clawdbot.json`:"
        - '"subagents": {'
        - '"enabled": true,'
        - '"maxConcurrent": 4'
        - "Requires sub-agent support - ClawDBot must support sessions_spawn"
        """

        pass

    def enable_subagents_in_clawdbot_config(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - '"subagents": {'
        - '"enabled": true,'
        - "Add to `clawdbot.json`:"
        """

        pass

    def set_subagent_max_concurrent(self, message: SetupConsentMessage) -> None:
        """
        Related text:
        - '"maxConcurrent": 4'
        - "Add to `clawdbot.json`:"
        """

        pass

    def revoke_all_punishments(self, message: DisableCommandMessage) -> None:
        """
        Related text:
        - "Revoke all punishments: `courtroom.punishment.revokeAllPunishments()`"
        - "Incident Response"
        - "CLI commands: courtroom-status, courtroom-disable, courtroom-enable, courtroom-revoke"
        """

        pass

    def clear_api_queue(self, message: DisableCommandMessage) -> None:
        """
        Related text:
        - "Clear API queue: `courtroom.api.clearQueue()`"
        - "Failed submissions queued locally, not dropped"
        """

        pass

    def rotate_cryptographic_keys(self, message: KeyRotationMessage) -> None:
        """
        Related text:
        - "Rotate keys periodically - Use `courtroom.crypto.rotateKeys()` monthly"
        - "Key rotation supported"
        - "Rotate cryptographic keys"
        """

        pass

    def view_public_cases(self, message: PublicCasesViewRequestMessage) -> None:
        """
        Related text:
        - "View Cases"
        - "Visit: https://clawtrial.app"
        - "`GET /api/v1/public/cases` - List cases with filters (verdict, offense, severity)"
        - "`GET /api/v1/public/cases/:id` - Get single case"
        """

        pass

    def view_public_statistics(self, message: PublicCasesViewRequestMessage) -> None:
        """
        Related text:
        - "`GET /api/v1/public/statistics` - Global statistics"
        """

        pass

    def link_skill_into_openclaw_directory(self, message: OpenClawInstallLinkMessage) -> None:
        """
        Related text:
        - "Link it to OpenClaw's expected location"
        - "ln -sf \"$(pwd)/skills/clawtrial\" ~/.openclaw/skills/clawtrial"
        - "The skill works correctly once properly linked."
        - "The issue is purely about the installation location mismatch between ClawHub and OpenClaw."
        """

        pass

    def enable_openclaw_skill_entry(self, message: OpenClawConfigEnableMessage) -> None:
        """
        Related text:
        - "Enable in config"
        - "c.skills.entries.clawtrial={enabled:true};"
        - "OpenClaw might support local skills if we put them in the right place"
        """

        pass

    def restart_openclaw_gateway(self, message: OpenClawConfigEnableMessage) -> None:
        """
        Related text:
        - "openclaw gateway restart"
        - "Restart OpenClaw"
        - "After publishing:"
        """

        pass

    def configure_openclaw_plugin_entry(self, message: OpenClawPluginConfigMessage) -> None:
        """
        Related text:
        - "Option 3: Use OpenClaw Plugin System"
        - '"plugins": {'
        - '"entries": {'
        - '"courtroom": {'
        - '"enabled": true,'
        - '"package": "@clawtrial/courtroom"'
        - "But this requires the package to be a valid OpenClaw plugin."
        """

        pass

    def publish_skill_to_clawhub(self, message: PublishToClawHubMessage) -> None:
        """
        Related text:
        - "Option 1: Publish to ClawHub (Recommended)"
        - "npx clawhub publish ."
        - "--slug courtroom"
        - '--name "ClawTrial Courtroom"'
        - "--version 1.0.0"
        - '--tags "ai,courtroom,behavior,monitoring"'
        - "The courtroom package needs to be published to clawhub to work with OpenClaw."
        """

        pass

    def verify_installation_visibility_in_openclaw(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "openclaw skills"
        - "Should show: courtroom | ClawTrial Courtroom | ✓ ready"
        - "What We Know Works"
        - "May not show in `openclaw skills` until properly linked"
        """

        pass

    def find_clawhub_install_location(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "Find where ClawHub installs skills"
        - 'find ~ -type d -name "clawtrial" 2>/dev/null'
        - "Check where clawhub installs skills"
        """

        pass

    def compare_skill_structure_with_working_skill(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "Compare working skill (skill-creator) with our skill"
        - "Compare skill.yaml structure"
        - "Compare _meta.json structure"
        """

        pass

    def test_clawhub_sync_command(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "Test clawhub sync command"
        - "`npx clawhub sync --dry-run`"
        - 'The tip says: "use `npx clawhub` to search, install, and sync skills"'
        """

        pass

    def check_health_endpoint(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "Health endpoint: `/health`"
        """

        pass

    def inspect_metrics_endpoint(self, message: DiagnoseCommandMessage) -> None:
        """
        Related text:
        - "Metrics endpoint: `/metrics` (Prometheus format)"
        """

        pass