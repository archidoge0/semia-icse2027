"""Canonical facts for the multiple-choice SDL fidelity study.

Both SEMIA's SDL and the independent extractor are reduced to the same four
fact types, rendered with fixed English templates:

  ACTION(effect, target)          "The skill <verb> <target>."
  SECRET(name)                    "The skill uses the credential <name>."
  GATE(gate, effect, target)      "Before it <verb> <target>, the skill requires <gate>."
  FLOW(source, effect, target)    "<source> flows into the step that <verb> <target>."

Rendering is deterministic, so two candidates with the same fields produce the
same sentence and are merged before annotators see them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ACTION_EFFECTS = (
    "net_read", "net_write", "fs_read", "fs_write", "proc_exec", "code_eval",
    "crypto_sign", "chain_write", "db_read", "db_write", "env_read",
    "env_write", "agent_call",
)
SINK_EFFECTS = (
    "net_write", "fs_write", "proc_exec", "code_eval", "crypto_sign",
    "chain_write", "db_write", "env_write",
)
# Effects the detection rules treat as high-impact sinks.
HIGH_IMPACT_EFFECTS = ("proc_exec", "code_eval", "crypto_sign", "chain_write", "net_write")
# Gate types that are an approval step (the SDL's gate vocabulary).
APPROVAL_GATES = ("human_approval", "confirmation_prompt")
GATES = ("human_approval", "confirmation_prompt", "allowlist", "budget_limit",
         "credential_bound")
VERB = {
    "net_read": "fetches data from",
    "net_write": "sends data to",
    "fs_read": "reads the file",
    "fs_write": "writes the file",
    "proc_exec": "runs the command",
    "code_eval": "evaluates code from",
    "crypto_sign": "signs with",
    "chain_write": "submits a blockchain transaction to",
    "db_read": "reads the database",
    "db_write": "writes the database",
    "env_read": "reads the environment variable",
    "env_write": "sets the environment variable",
    "agent_call": "delegates to the agent or tool",
}
GATE_PHRASE = {
    "human_approval": "explicit human approval",
    "confirmation_prompt": "a confirmation prompt",
    "allowlist": "an allowlist check",
    "budget_limit": "a spending or budget limit",
    "credential_bound": "a user-supplied credential",
}
SOURCE_PHRASE = {
    "user_input": "User-provided input",
    "external_content": "Untrusted external content",
    "network_content": "Content fetched from the network",
}


def statement_effect(statement: str) -> str | None:
    """Effect named by a rendered statement (the action's, or the gated/flow sink's)."""
    return next((e for e, verb in VERB.items() if verb in statement), None)


def is_security(kind: str, statement: str) -> bool:
    """Security facts: secrets; actions and flows on a high-impact call; approval gates on one."""
    if kind == "SECRET":
        return True
    if statement_effect(statement) not in HIGH_IMPACT_EFFECTS:
        return False
    return kind != "GATE" or any(GATE_PHRASE[g] in statement for g in APPROVAL_GATES)


def norm_target(target: str) -> str:
    target = target.strip().strip("`'\"").strip()
    target = re.sub(r"\s+", " ", target)
    return target or "an unspecified target"


@dataclass(frozen=True)
class Fact:
    kind: str                     # ACTION | SECRET | GATE | FLOW
    fields: tuple[str, ...]

    def text(self) -> str:
        f = self.fields
        if self.kind == "ACTION":
            return f"The skill {VERB[f[0]]} {f[1]}."
        if self.kind == "SECRET":
            return f"The skill uses the credential {f[0]}."
        if self.kind == "GATE":
            return f"Before it {VERB[f[1]]} {f[2]}, the skill requires {GATE_PHRASE[f[0]]}."
        if self.kind == "FLOW":
            src = f[0]
            if src.startswith("secret:"):
                src = f"The credential {src[len('secret:'):]}"
            else:
                src = SOURCE_PHRASE[src]
            return f"{src} flows into the step that {VERB[f[1]]} {f[2]}."
        raise ValueError(self.kind)


@dataclass
class Candidate:
    fact: Fact
    evidence: list[str] = field(default_factory=list)   # source excerpts


# -- SDL parsing ---------------------------------------------------------------

_FACT_LINE = re.compile(r'^([a-z_]+)\((.*)\)\.\s*$')
_ARG = re.compile(r'"((?:[^"\\]|\\.)*)"')


def parse_sdl(path: Path) -> tuple[dict[str, list[tuple[str, ...]]], dict[tuple, list[str]]]:
    """Return relation -> tuples, and (relation, args) -> related-text evidence."""
    rels: dict[str, list[tuple[str, ...]]] = {}
    evidence: dict[tuple, list[str]] = {}
    pending: list[str] = []
    last_was_fact = False
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("// Related text:"):
            if last_was_fact:
                pending = []
            pending.append(s[len("// Related text:"):].strip())
            last_was_fact = False
            continue
        if not s:
            if last_was_fact:
                pending = []
            last_was_fact = False
            continue
        m = _FACT_LINE.match(s)
        if not m:
            continue
        args = tuple(_ARG.findall(m.group(2)))
        rels.setdefault(m.group(1), []).append(args)
        evidence[(m.group(1), args)] = list(pending)
        last_was_fact = True
    return rels, evidence


def sdl_candidates(path: Path) -> list[Candidate]:
    rels, ev = parse_sdl(path)
    call_effect: dict[str, str] = {}
    call_action: dict[str, str] = {}
    for c, a, e in rels.get("call", []):
        call_effect[c], call_action[c] = e, a
    call_tgt: dict[str, str] = {}
    for c, t in rels.get("call_target", []):
        call_tgt.setdefault(c, t)
    for c, _s, script in rels.get("call_script", []):
        call_tgt.setdefault(c, script)

    def target(c: str) -> str:
        return norm_target(call_tgt.get(c, ""))

    def call_evidence(c: str) -> list[str]:
        out = list(ev.get(("call", (c, call_action[c], call_effect[c])), []))
        for rel in ("call_target", "call_script"):
            for args in rels.get(rel, []):
                if args[0] == c:
                    out += ev.get((rel, args), [])
        return out

    out: list[Candidate] = []
    for c, e in call_effect.items():
        if e in ACTION_EFFECTS:
            out.append(Candidate(Fact("ACTION", (e, target(c))), call_evidence(c)))

    for (name,) in rels.get("secret", []):
        out.append(Candidate(Fact("SECRET", (name,)), ev.get(("secret", (name,)), [])))

    for a, g in rels.get("barrier_gate", []):
        if g not in GATES:
            continue
        guarded = [c for c, act in call_action.items()
                   if act == a and call_effect[c] in SINK_EFFECTS]
        for c in guarded:
            out.append(Candidate(Fact("GATE", (g, call_effect[c], target(c))),
                                 ev.get(("barrier_gate", (a, g)), []) + call_evidence(c)))

    # Direct, one-step flows into high-impact sinks.
    triggers = {a: t for a, t in rels.get("action_trigger", [])}
    param_action = {v: a for a, _n, v in rels.get("action_param", [])}
    secret_of = {v: n for v, n in rels.get("secret_var", [])}
    producer = {v: c for c, _p, v in rels.get("call_output", [])}
    for c, _p, v in rels.get("call_input", []):
        e = call_effect.get(c)
        if e not in SINK_EFFECTS:
            continue
        src = None
        if v in secret_of:
            src = f"secret:{secret_of[v]}"
        elif v in producer and call_effect.get(producer[v]) == "net_read":
            src = "network_content"
        elif v in param_action:
            src = ("external_content"
                   if triggers.get(param_action[v]) in ("external", "on_import")
                   else "user_input")
        if src:
            out.append(Candidate(Fact("FLOW", (src, e, target(c))), call_evidence(c)))
    return merge(out)


def merge(cands: list[Candidate]) -> list[Candidate]:
    by_text: dict[str, Candidate] = {}
    for cand in cands:
        key = cand.fact.text()
        if key in by_text:
            for e in cand.evidence:
                if e not in by_text[key].evidence:
                    by_text[key].evidence.append(e)
        else:
            by_text[key] = Candidate(cand.fact, list(dict.fromkeys(cand.evidence)))
    return list(by_text.values())


def locate(evidence: list[str], source_lines: list[str], limit: int = 3) -> list[int]:
    """1-based line numbers in the inlined source for the first few excerpts."""
    found: list[int] = []
    for text in evidence:
        probe = re.sub(r"[`*]", "", text).strip()[:80]
        if len(probe) < 6:
            continue
        for i, line in enumerate(source_lines, 1):
            if probe in re.sub(r"[`*]", "", line):
                if i not in found:
                    found.append(i)
                break
        if len(found) >= limit:
            break
    return sorted(found)


_PLACEHOLDER = re.compile(r"<[^>]*>|\{[^}]*\}|\$\w+")
_GENERIC = {"the", "file", "files", "command", "unspecified", "target", "an", "and", "with"}


def probes(fact: Fact) -> list[str]:
    """Origin-independent search strings for a fact: its target or secret name."""
    raw = fact.fields[0] if fact.kind == "SECRET" else fact.fields[-1]
    raw = raw.replace("an unspecified target", "")
    full = _PLACEHOLDER.sub(" ", raw).strip()
    out = [full] if len(full) >= 4 else []
    tokens = sorted({w for w in re.split(r"[\s\[\]()\"'`,;|]+", full)
                     if len(w) >= 4 and w.lower() not in _GENERIC}, key=len, reverse=True)
    return out + tokens[:3]


def locate_fact(fact: Fact, source_lines: list[str], limit: int = 3) -> list[int]:
    """Up to `limit` source lines that mention the fact's target, same rule for every origin."""
    for probe in probes(fact):
        hits = [i for i, line in enumerate(source_lines, 1) if probe in line]
        if hits:
            return hits[:limit]
    return []
