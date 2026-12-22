"""Stage 2 identity and validation of persisted CGRS iterations."""
from __future__ import annotations

import json
import os
from pathlib import Path

from .. import llm
from ..checkpoint import atomic_write, conflict, digest, fingerprint
from . import synthesize
from .checker import SDL_VERSION, check
from .scorer import score


def identity(skill_id: str, document: str, units: list[dict], system_prompt: str,
             budget: int, retries: int,
             incomplete_retries: int = synthesize.DEFAULT_INCOMPLETE_RETRIES) -> dict:
    """Hash effective inputs only. Do not persist endpoint URLs or credentials."""
    provider = llm._get_provider()
    family = {"anthropic": "ANTHROPIC", "kimi": "KIMI"}.get(provider, "OPENAI")
    model = os.getenv(f"SEMIA_AUDIT_{family}_MODEL")
    endpoint = (llm._get_anthropic_endpoint() if provider == "anthropic"
                else os.getenv(f"SEMIA_AUDIT_{family}_ENDPOINT"))
    thinking = provider == "anthropic" and llm._is_thinking_enabled()
    parts = {
        "sdl_version": SDL_VERSION,
        "skill": digest(skill_id), "document": digest(document), "units": fingerprint(units),
        "backend": fingerprint([provider, model, endpoint, thinking,
                                llm._get_thinking_budget() if thinking else None]),
        "prompts": fingerprint([system_prompt, synthesize.SKILL_DOCUMENT_TEMPLATE,
                                synthesize.USER_PROMPT_TEMPLATE, synthesize.REVIEW_PROMPT_TEMPLATE,
                                synthesize.RETRY_PROMPT_TEMPLATE]),
        "budget": fingerprint([budget, retries, incomplete_retries, synthesize.DISTANCE_THRESHOLD]),
    }
    # The rendered system prompt already includes the SDL schema and examples.
    # Stage 3 policies deliberately do not participate in this signature.
    for name in ("checker", "scorer", "extract", "patch", "synthesize"):
        parts[name] = digest(Path(__file__).with_name(name + ".py").read_text(encoding="utf-8"))
    parts["transport"] = digest(Path(llm.__file__).read_text(encoding="utf-8"))
    return dict(fingerprint=fingerprint(parts), components=parts, provider=provider, model=model,
                n_iterations=budget, max_retries=retries, incomplete_retries=incomplete_retries,
                distance_threshold=synthesize.DISTANCE_THRESHOLD)


def _truncation(directory: Path, signature: dict, iteration: int, run_id: str) -> dict | None:
    """Require an exhausted output-length retry budget in one invocation."""
    journal = directory / "stage2_validation_errors.jsonl"
    if not run_id or not journal.exists():
        return None
    with journal.open(encoding="utf-8") as stream:
        attempts = {r["attempt"] for r in map(json.loads, stream)
                    if r["run_id"] == run_id and r["fingerprint"] == signature["fingerprint"]
                    and r["iteration"] == iteration and r.get("stop_reason") == "max_tokens"
                    and any(e["code"] == "INCOMPLETE" for e in r["errors"])}
    if len(attempts) != signature["incomplete_retries"] + 1:
        return None
    return dict(iteration=iteration, run_id=run_id, reason="max_tokens", attempts=sorted(attempts))


def finalize_truncated(directory: Path, signature: dict, document: str, units: list,
                       run_id: str) -> bool:
    """Publish only the best verified candidate. Caller holds the skill lock."""
    meta = directory / "stage2_metadata.json"
    if not meta.exists():
        return False
    trace, _, best, done = load(directory, signature, document, units, signature["n_iterations"], None)
    if done or best is None or len(trace) >= signature["n_iterations"]:
        return False
    evidence = _truncation(directory, signature, len(trace), run_id)
    if not evidence:
        return False
    state = json.loads(meta.read_text(encoding="utf-8"))
    state.pop("pending_candidate", None)
    state.update(completed=True, stop_reason="truncated", truncation=evidence)
    atomic_write(meta, json.dumps(state, indent=2) + "\n")
    atomic_write(directory / "stage2_skill_facts.dl", best)
    return True


def load(directory: Path, signature: dict, document: str, units: list,
         budget: int, resume: int | None) -> tuple[list, list, str | None, bool]:
    """Return the full iteration trace, accepted chain, best source and skip flag."""
    meta = directory / "stage2_metadata.json"
    final = directory / "stage2_skill_facts.dl"
    saved = {p.name for p in directory.glob("stage2_skill_facts_*.dl")}
    if not meta.exists():
        if saved or final.exists() or any(directory.glob("stage3_*")) or resume is not None:
            raise conflict(directory, "missing Stage 2 metadata")
        return [], [], None, False

    try:
        state = json.loads(meta.read_text(encoding="utf-8"))
        if not isinstance(state, dict) or not state.get("fingerprint"):
            raise ValueError("legacy or missing fingerprint")
        if state["fingerprint"] != signature["fingerprint"]:
            changes = [k for k, v in signature["components"].items()
                       if state.get("components", {}).get(k) != v]
            raise ValueError("Stage 2 fingerprint mismatch: " + ", ".join(changes))
        if any(state[key] != value for key, value in signature.items()):
            raise ValueError("inconsistent checkpoint configuration")
        if digest(state["skill_id"]) != signature["components"]["skill"]:
            raise ValueError("inconsistent skill ID")
        trace = state["iterations"]
        if not isinstance(trace, list) or len(trace) > budget:
            raise ValueError("invalid iteration trace")
        first_valid = bool(trace and trace[0]["valid"] and trace[0]["attempts"] == 1)
        if state["first_attempt_valid"] != first_valid:
            raise ValueError("inconsistent first-attempt status")
        chain = []
        best = None
        selected = None
        source = None
        reached = False
        pending = state.get("pending_candidate")
        recover = None
        for idx, record in enumerate(trace):
            if reached or record["iteration"] != idx or record["parent"] != selected:
                raise ValueError("inconsistent iteration or parent")
            if (type(record["attempts"]) is not int
                    or not 1 <= record["attempts"] <= state["max_retries"] + state["incomplete_retries"] + 1):
                raise ValueError("invalid attempt count")
            if not record["valid"]:
                continue
            path = directory / f"stage2_skill_facts_{idx}.dl"
            if path.name in saved:
                saved.remove(path.name)
                candidate = path.read_text(encoding="utf-8")
            elif idx == len(trace) - 1 and pending is not None:
                candidate = pending
                recover = path, candidate
            else:
                raise ValueError(f"missing {path.name}")
            if digest(candidate) != record["source_sha256"] or check(candidate, skill_document=document):
                raise ValueError(f"invalid or modified {path.name}")
            value = score(candidate, units).composite
            accepted = best is None or value >= best
            if round(value, 6) != record["score"] or record["accepted"] != accepted:
                raise ValueError(f"inconsistent score at iteration {idx}")
            if accepted:
                best, selected = value, idx
                chain.append(idx)
                source = candidate
            reached = 1 - value < synthesize.DISTANCE_THRESHOLD
        if saved or state["chain"] != chain or state["selected_iteration"] != selected:
            raise ValueError("stray candidates or inconsistent accepted chain")
        if resume is not None and resume != selected:
            raise ValueError("explicit resume must name the current best iteration")
        done = selected is not None and (reached or len(trace) == budget)
        if state["stop_reason"] == "truncated":
            evidence = state.get("truncation", {})
            if (not state["completed"] or done or selected is None or not isinstance(evidence, dict)
                    or evidence != _truncation(directory, signature, len(trace), evidence.get("run_id"))):
                raise ValueError("unverified truncation fallback")
            done = True
        elif state["completed"] and (not done or state["stop_reason"] != ("threshold" if reached else "exhausted")):
            raise ValueError("inconsistent completion state")
        if final.exists() and (not done or final.read_text(encoding="utf-8") != source):
            raise ValueError("published facts differ from the selected candidate")
        if not done and any(directory.glob("stage3_*")):
            raise ValueError("Stage 3 results exist without a completed synthesis")
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        raise conflict(directory, f"cannot reuse Stage 2: {exc}") from exc

    if recover:
        atomic_write(*recover)
    if state["stop_reason"] == "truncated" and not final.exists():
        atomic_write(final, source)
    if state["completed"] and final.exists():
        return trace, chain, source, True
    if selected is None and len(trace) == budget:
        # A previous run exhausted its budget without publishing any result.
        return [], [], None, False
    return trace, chain, source, False
