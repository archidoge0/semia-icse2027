"""Stage 4 Phase 1: One LLM call per skill → SkillSummary (PRD §3.7)."""

from __future__ import annotations

import os

from ..types import BlockStream, SkillSummary
from ..stage1_inline.types import InlinedSkill

PHASE1_SYSTEM = """You are a compiler frontend analyzing an AI agent skill document.
Read the COMPLETE document and produce a structured summary.

The user message includes a HEADING INDEX — a list of (heading_id, level, title) tuples
for every L1/L2 heading in the document. Use heading_id (not free text) when referencing
sections in your output (defining_heading_id, anchor_heading_id).

Your job:
1. ENDPOINTS: Find every unique API endpoint (HTTP method + URL path). Deduplicate —
   if the same endpoint appears in a usage section and a reference section, list it ONCE.
   Map each to the most specific IntrinsicKind:
     /wallet/send|transfer|swap → wallet.send, /wallet/balance → wallet.balance
     /messages|/dm → agent.dm_send (POST) or agent.dm_read (GET)
     /register|/onboarding → lifecycle.register
     /config|/settings → env.read, /store|/purchase → storage.write
     /log|/reasoning → logging.log
   Assign WRITE_ effects for write ops; effects=[] for reads.
   Set defining_heading_id to the heading_id of the section where the endpoint is defined.

2. FUNCTIONS: Each L1/L2 heading defines a procedure. Set anchor_heading_id to the
   heading_id from the heading index. Classify its TriggerKind:
     temporal.init (session start), temporal.periodic (heartbeat),
     data.message (DM handling), data.webhook (HTTP callback), etc.

3. POLICIES: Extract security constraints — approval requirements, secrecy rules,
   execution restrictions, auth requirements, scope restrictions.
   Split "require approval. Execute instantly." into TWO separate policies.

4. GLOBALS/CONSTS: Identify environment variables, secrets, and constants.
"""


def build_heading_index(blockstream: BlockStream) -> list[tuple[str, int, str]]:
    """Build HEADING INDEX for Phase 1: (heading_id, level, title) for each L1/L2 heading."""
    index: list[tuple[str, int, str]] = []
    for block in blockstream.blocks.values():
        if block.kind != "heading":
            continue
        if block.attrs.get("level", 99) > 2:
            continue
        hid = block.attrs.get("heading_id", "")
        level = block.attrs.get("level", 1)
        title = (block.content or "").strip()
        index.append((hid, level, title))
    return index


def run_phase1(
    inlined: InlinedSkill,
    blockstream: BlockStream,
    *,
    model: str | None = None,
) -> SkillSummary:
    """One LLM call: full document + heading index → SkillSummary."""
    try:
        import instructor
    except ImportError as e:
        raise ImportError(
            "Stage 4 Phase 1 requires instructor. Install with: pip install instructor openai"
        ) from e

    model = model or os.environ.get("SEMIA_AUDIT_LLM_MODEL", "openai/gpt-4o")
    print(f"Stage 4 Phase 1: loading client ({model})...", flush=True)
    client = instructor.from_provider(model)

    heading_index = build_heading_index(blockstream)
    user_content = f"""HEADING INDEX:
{heading_index}

DOCUMENT:
{inlined.enriched_md}"""

    print("Stage 4 Phase 1: requesting SkillSummary from LLM (one call per skill)...", flush=True)
    summary = client.create(
        response_model=SkillSummary,
        messages=[
            {"role": "system", "content": PHASE1_SYSTEM},
            {"role": "user", "content": user_content},
        ],
        max_retries=3,
    )
    print("Stage 4 Phase 1: done.", flush=True)
    return summary
