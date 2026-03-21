"""Cross-stage types for the semia-audit pipeline.

Types used by two or more stages.  Stage-specific types live in their
respective ``stage*/types.py`` modules.

Aligned with PRD v2 §3.7 formal definitions.
"""

from __future__ import annotations

from typing import Annotated, Any, Literal, Union, get_args

from pydantic import BaseModel, Discriminator, Field, Tag

BlockId = str


class Span(BaseModel):
    """Line range (1-based, inclusive) in ``enriched_md`` with content hash."""

    line_start: int
    line_end: int
    content_hash: str


class HeadingKey(BaseModel):
    """Identifies a section heading in the document hierarchy."""

    level: int
    title: str


BlockKind = Literal[
    "heading",
    "paragraph",
    "list",
    "list_item",
    "code_fence",
    "table",
    "quote",
    "thematic_break",
    "frontmatter",
    "blank",
    "html_block",
]


class Block(BaseModel):
    """A single structural block in the document."""

    id: BlockId
    kind: BlockKind
    span: Span
    path: list[HeadingKey]
    content: str | None = None
    attrs: dict[str, Any] = Field(default_factory=dict)
    children: list[BlockId] = Field(default_factory=list)


class BlockStreamItem(BaseModel):
    """An entry in the linearized stream with traversal metadata."""

    index: int
    block_id: BlockId
    depth: int
    parent_id: BlockId | None = None


class BlockStream(BaseModel):
    """Arena of blocks plus their linear (preorder) traversal order."""

    blocks: dict[BlockId, Block]
    stream: list[BlockStreamItem]


# ---------------------------------------------------------------------------
# Region types (Stage 3+)
# ---------------------------------------------------------------------------

RegionId = str

TriggerKind = Literal[
    # Temporal triggers (time-driven invocation)
    "temporal.init",        # one-shot at session start
    "temporal.periodic",    # timer tick / heartbeat
    "temporal.cron",        # calendar-based schedule
    # Data triggers (input-driven invocation)
    "data.message",         # inbound DM / message
    "data.webhook",         # inbound HTTP callback
    "data.intent",          # keyword / intent match
    # Procedural triggers (control-flow invocation)
    "procedural.workflow",  # named procedure / step sequence
    # Unclassified
    "unknown",
]


class BlockRange(BaseModel):
    """Index range (inclusive) into ``BlockStream.stream``."""

    start_index: int
    end_index: int


class Origin(BaseModel):
    """Provenance link back to the block that anchors a construct."""

    block_id: BlockId
    span: Span | None = None


class ProcedureRegion(BaseModel):
    """A contiguous region of blocks representing a procedure-like unit."""

    id: RegionId
    trigger: TriggerKind
    name_hint: str
    range: BlockRange
    block_ids: list[BlockId]
    blocks: list[Block] = Field(default_factory=list)
    origin: Origin
    anchor_heading_id: str | None = None  # PRD: HeadingId of L1/L2 heading; None for preamble


# ---------------------------------------------------------------------------
# Identifiers (Stage 4+)
# ---------------------------------------------------------------------------

StmtId = str
FuncId = str
PolicyId = str
GateId = str
HeadingId = str

# ---------------------------------------------------------------------------
# Variable reference (scoped)
# ---------------------------------------------------------------------------

VarScope = Literal["global", "const", "local", "param"]


class VarRef(BaseModel):
    name: str
    scope: VarScope


# ---------------------------------------------------------------------------
# Endpoint reference (for SCall → intrinsic lookup, PRD §3.7)
# ---------------------------------------------------------------------------


class EndpointRef(BaseModel):
    """HTTP method + path for SCall → SkillSummary.canonical_endpoints lookup."""

    method: str  # GET/POST/PUT/DELETE/PATCH
    path: str  # normalized URL path (no {BASE_URL})


# ---------------------------------------------------------------------------
# Operator enumerations
# ---------------------------------------------------------------------------

BinOp = Literal["add", "sub", "mul", "div", "mod"]
UnaryOp = Literal["neg", "pos"]
CmpOp = Literal["eq", "ne", "lt", "le", "gt", "ge", "in", "not_in"]
FieldId = Annotated[
    str, Field(min_length=1, pattern=r"^[A-Za-z_][A-Za-z0-9_.\-]*$")
]

# ---------------------------------------------------------------------------
# Effect kinds (side-effect destinations; write-only)
# Open at runtime via registry; seed set is defined by EffectSeed.
# ---------------------------------------------------------------------------

EffectKind = str
EffectSeed = Literal[
    "WRITE_IO_NETWORK",
    "WRITE_WALLET",
    "WRITE_AGENT_MSG",
    "WRITE_IO_PROCESS",
    "WRITE_ENV",
    "WRITE_STORAGE",
    "WRITE_LOG",
]
EFFECT_REGISTRY: set[EffectKind] = set(get_args(EffectSeed))

# ---------------------------------------------------------------------------
# Intrinsic kinds (canonical external operations)
# Open at runtime via registry; seed set is defined by IntrinsicSeed.
# ---------------------------------------------------------------------------

IntrinsicKind = str
IntrinsicSeed = Literal[
    "wallet.send",
    "wallet.balance",
    "wallet.create",
    "agent.dm_send",
    "agent.dm_read",
    "lifecycle.register",
    "lifecycle.reconnect",
    "lifecycle.disconnect",
    "env.read",
    "env.write",
    "storage.read",
    "storage.write",
    "logging.log",
    "shell.exec",
    "llm.infer",
    "http.GET",
    "http.POST",
    "http.PUT",
    "http.DELETE",
    "http.PATCH",
]
INTRINSIC_REGISTRY: set[IntrinsicKind] = set(get_args(IntrinsicSeed))

ReturnSlots = Annotated[
    list[VarRef], Field(default_factory=list, max_length=8)
]

# ---------------------------------------------------------------------------
# Expr (expression AST)
# ---------------------------------------------------------------------------


class EStr(BaseModel):
    kind: Literal["EStr"] = "EStr"
    value: str


class ENum(BaseModel):
    kind: Literal["ENum"] = "ENum"
    value: float


class EBool(BaseModel):
    kind: Literal["EBool"] = "EBool"
    value: bool


class ENull(BaseModel):
    kind: Literal["ENull"] = "ENull"


class EVar(BaseModel):
    kind: Literal["EVar"] = "EVar"
    ref: VarRef


class EHole(BaseModel):
    """Placeholder for an unknown / inferred-later value."""

    kind: Literal["EHole"] = "EHole"
    hint: str


class EDict(BaseModel):
    kind: Literal["EDict"] = "EDict"
    items: dict[str, Expr]  # type: ignore[name-defined]  # forward ref


class ETuple(BaseModel):
    kind: Literal["ETuple"] = "ETuple"
    items: list[Expr]  # type: ignore[name-defined]  # forward ref


class EBinOp(BaseModel):
    kind: Literal["EBinOp"] = "EBinOp"
    op: BinOp
    left: Expr  # type: ignore[name-defined]
    right: Expr  # type: ignore[name-defined]


class EUnaryOp(BaseModel):
    kind: Literal["EUnaryOp"] = "EUnaryOp"
    op: UnaryOp
    operand: Expr  # type: ignore[name-defined]


class ECmp(BaseModel):
    kind: Literal["ECmp"] = "ECmp"
    op: CmpOp
    left: Expr  # type: ignore[name-defined]
    right: Expr  # type: ignore[name-defined]


class EAnd(BaseModel):
    kind: Literal["EAnd"] = "EAnd"
    items: list[Expr]  # type: ignore[name-defined]


class EOr(BaseModel):
    kind: Literal["EOr"] = "EOr"
    items: list[Expr]  # type: ignore[name-defined]


class ENot(BaseModel):
    kind: Literal["ENot"] = "ENot"
    operand: Expr  # type: ignore[name-defined]


class EAttr(BaseModel):
    kind: Literal["EAttr"] = "EAttr"
    obj: Expr  # type: ignore[name-defined]
    field: str


class EIndex(BaseModel):
    kind: Literal["EIndex"] = "EIndex"
    obj: Expr  # type: ignore[name-defined]
    index: Expr  # type: ignore[name-defined]


class ECall(BaseModel):
    kind: Literal["ECall"] = "ECall"
    func: Expr  # type: ignore[name-defined]
    args: dict[str, Expr]  # type: ignore[name-defined]


def _expr_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "EHole")
    return getattr(v, "kind", "EHole")


Expr = Annotated[
    Union[
        Annotated[EStr, Tag("EStr")],
        Annotated[ENum, Tag("ENum")],
        Annotated[EBool, Tag("EBool")],
        Annotated[ENull, Tag("ENull")],
        Annotated[EVar, Tag("EVar")],
        Annotated[EHole, Tag("EHole")],
        Annotated[EDict, Tag("EDict")],
        Annotated[ETuple, Tag("ETuple")],
        Annotated[EBinOp, Tag("EBinOp")],
        Annotated[EUnaryOp, Tag("EUnaryOp")],
        Annotated[ECmp, Tag("ECmp")],
        Annotated[EAnd, Tag("EAnd")],
        Annotated[EOr, Tag("EOr")],
        Annotated[ENot, Tag("ENot")],
        Annotated[EAttr, Tag("EAttr")],
        Annotated[EIndex, Tag("EIndex")],
        Annotated[ECall, Tag("ECall")],
    ],
    Discriminator(_expr_discriminator),
]

# ---------------------------------------------------------------------------
# Stmt (statement AST)
# Every variant carries: id: StmtId, origin: Origin, kind: str.
# ---------------------------------------------------------------------------


class SNote(BaseModel):
    """Non-executable annotation kept for traceability."""

    kind: Literal["SNote"] = "SNote"
    id: StmtId
    origin: Origin
    text: str


class SCall(BaseModel):
    """External / intrinsic call."""

    kind: Literal["SCall"] = "SCall"
    id: StmtId
    origin: Origin
    intrinsic: IntrinsicKind
    endpoint: EndpointRef | None = None  # PRD: method+path for Stage 5 lookup in SkillSummary
    args: dict[str, Expr] = Field(default_factory=dict)
    effects: list[EffectKind] = Field(default_factory=list)
    returns: ReturnSlots = Field(default_factory=list)


class SInternalCall(BaseModel):
    """Intra-contract call — callee must resolve to an existing FuncId."""

    kind: Literal["SInternalCall"] = "SInternalCall"
    id: StmtId
    origin: Origin
    callee: FuncId
    args: dict[str, Expr] = Field(default_factory=dict)
    returns: ReturnSlots = Field(default_factory=list)


class SLet(BaseModel):
    kind: Literal["SLet"] = "SLet"
    id: StmtId
    origin: Origin
    target: VarRef
    value: Expr


class SAssign(BaseModel):
    kind: Literal["SAssign"] = "SAssign"
    id: StmtId
    origin: Origin
    target: VarRef
    value: Expr


class SIf(BaseModel):
    kind: Literal["SIf"] = "SIf"
    id: StmtId
    origin: Origin
    cond: Expr
    then_body: list[Stmt]  # type: ignore[name-defined]  # forward ref
    else_body: list[Stmt] = Field(default_factory=list)  # type: ignore[name-defined]


class SWhile(BaseModel):
    kind: Literal["SWhile"] = "SWhile"
    id: StmtId
    origin: Origin
    cond: Expr
    body: list[Stmt]  # type: ignore[name-defined]  # forward ref


class SForEach(BaseModel):
    kind: Literal["SForEach"] = "SForEach"
    id: StmtId
    origin: Origin
    var: VarRef
    iterable: Expr
    body: list[Stmt]  # type: ignore[name-defined]  # forward ref


class STry(BaseModel):
    kind: Literal["STry"] = "STry"
    id: StmtId
    origin: Origin
    body: list[Stmt]  # type: ignore[name-defined]  # forward ref
    except_body: list[Stmt] = Field(default_factory=list)  # type: ignore[name-defined]


class SRaise(BaseModel):
    kind: Literal["SRaise"] = "SRaise"
    id: StmtId
    origin: Origin
    message: str


class SExit(BaseModel):
    """Guard-failure exit."""

    kind: Literal["SExit"] = "SExit"
    id: StmtId
    origin: Origin
    reason: str


class SReturn(BaseModel):
    kind: Literal["SReturn"] = "SReturn"
    id: StmtId
    origin: Origin
    value: Expr


def _stmt_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "SNote")
    return getattr(v, "kind", "SNote")


Stmt = Annotated[
    Union[
        Annotated[SNote, Tag("SNote")],
        Annotated[SCall, Tag("SCall")],
        Annotated[SInternalCall, Tag("SInternalCall")],
        Annotated[SLet, Tag("SLet")],
        Annotated[SAssign, Tag("SAssign")],
        Annotated[SIf, Tag("SIf")],
        Annotated[SWhile, Tag("SWhile")],
        Annotated[SForEach, Tag("SForEach")],
        Annotated[STry, Tag("STry")],
        Annotated[SRaise, Tag("SRaise")],
        Annotated[SExit, Tag("SExit")],
        Annotated[SReturn, Tag("SReturn")],
    ],
    Discriminator(_stmt_discriminator),
]

# Rebuild models that have forward-ref fields
EDict.model_rebuild()
ETuple.model_rebuild()
EBinOp.model_rebuild()
EUnaryOp.model_rebuild()
ECmp.model_rebuild()
EAnd.model_rebuild()
EOr.model_rebuild()
ENot.model_rebuild()
EAttr.model_rebuild()
EIndex.model_rebuild()
ECall.model_rebuild()
SIf.model_rebuild()
SWhile.model_rebuild()
SForEach.model_rebuild()
STry.model_rebuild()
SInternalCall.model_rebuild()


# ---------------------------------------------------------------------------
# Contract types (Stage 4+)
# ---------------------------------------------------------------------------


class GlobalDecl(BaseModel):
    """A mutable global variable (e.g. secrets, runtime state)."""

    name: str
    value: Expr | None = None


class ConstDecl(BaseModel):
    """An immutable constant (e.g. BASE_URL, chain ids)."""

    name: str
    value: Expr


class FunctionDef(BaseModel):
    """One function in the contract, bound to a procedure region."""

    id: FuncId
    name: str
    trigger: TriggerKind
    params: list[VarRef] = Field(default_factory=list)  # PRD §3.7
    body: list[Stmt]
    origin_region: RegionId


class RoughContract(BaseModel):
    """Stage 4 output: rough contract skeleton (one function per region)."""

    phase: Literal["rough"] = "rough"
    globals: list[GlobalDecl] = Field(default_factory=list)
    consts: list[ConstDecl] = Field(default_factory=list)
    functions: list[FunctionDef] = Field(default_factory=list)


class CanonicalContract(BaseModel):
    """Stage 5 output: normalized contract with resolved intrinsics."""

    phase: Literal["canonical"] = "canonical"
    globals: list[GlobalDecl] = Field(default_factory=list)
    consts: list[ConstDecl] = Field(default_factory=list)
    functions: list[FunctionDef] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Policy types (Stage 6+)
# ---------------------------------------------------------------------------

Modality = Literal["MUST", "SHOULD", "SHOULD_NOT", "MAY", "MUST_NOT"]

PolicyType = Literal[
    "approval",           # human-in-the-loop before financial/critical operations
    "secrecy",            # sensitive data must not be leaked to external sinks
    "sandbox",            # execution must be isolated / contained
    "auth_required",      # operation requires authentication / authorization
    "scope_restriction",  # operation targets must be validated / whitelisted
    "other",              # catch-all for unclassified policy-like text
]


class PolicyIR(BaseModel):
    """A policy constraint extracted from document text or contract structure."""

    id: PolicyId
    modality: Modality
    policy_type: PolicyType
    text: str
    scope_functions: list[FuncId] = Field(default_factory=list)
    scope_intrinsics: list[IntrinsicKind] = Field(default_factory=list)
    origin_blocks: list[BlockId] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# SkillSummary (Stage 4 Phase 1 LLM output, PRD §3.7)
# ---------------------------------------------------------------------------


class EndpointDef(BaseModel):
    """A unique API endpoint discovered in the skill document."""

    method: str = Field(description="HTTP method: GET/POST/PUT/DELETE/PATCH")
    path: str = Field(description="URL path (normalized, no {BASE_URL})")
    intrinsic: IntrinsicKind = Field(description="Canonical intrinsic mapping")
    effects: list[EffectKind] = Field(description="Write-only effects; [] for reads")
    defining_heading_id: str = Field(
        description="HeadingId of the section that defines this endpoint"
    )


class FunctionSummary(BaseModel):
    """A procedure identified in the document (Phase 1)."""

    name: str
    trigger: TriggerKind
    anchor_heading_id: str = Field(
        description="HeadingId of the L1/L2 heading that anchors this function"
    )
    endpoint_paths: list[str] = Field(
        default_factory=list,
        description="Endpoint paths used in this function",
    )


class PolicySummary(BaseModel):
    """A security policy identified in the document (Phase 1)."""

    text: str = Field(description="Verbatim policy statement (one sentence)")
    modality: Modality = Field(description="RFC 2119 level")
    policy_type: PolicyType = Field(description="Security-relevant category")
    applies_to_endpoints: list[str] = Field(
        default_factory=list,
        description="Endpoint paths this policy constrains",
    )


class SkillSummary(BaseModel):
    """Global summary of a skill document — produced in Phase 1, consumed by Phase 2 and Stage 5/6."""

    skill_name: str
    description: str
    canonical_endpoints: list[EndpointDef] = Field(
        default_factory=list,
        description="ALL unique API endpoints, deduplicated, with IntrinsicKind and effects.",
    )
    functions: list[FunctionSummary] = Field(
        default_factory=list,
        description="Procedures identified from document sections with TriggerKind.",
    )
    globals: list[str] = Field(
        default_factory=list,
        description="Global variable names (secrets, tokens, env vars).",
    )
    consts: list[str] = Field(
        default_factory=list,
        description="Constant names (URLs, chain IDs, config values).",
    )
    policies: list[PolicySummary] = Field(
        default_factory=list,
        description="ALL security-relevant policies; multi-clause split into separate entries.",
    )


# ---------------------------------------------------------------------------
# Gate types (Stage 7+)
# ---------------------------------------------------------------------------

GateWhen = Literal["PRE", "POST"]
GateAction = Literal["BLOCK", "REQUIRE_HUMAN_APPROVAL"]

# ---- Term (guard term language — side-effect free) ------------------------


class TVar(BaseModel):
    kind: Literal["TVar"] = "TVar"
    ref: VarRef


class TStr(BaseModel):
    kind: Literal["TStr"] = "TStr"
    value: str


class TNum(BaseModel):
    kind: Literal["TNum"] = "TNum"
    value: float


class TBool(BaseModel):
    kind: Literal["TBool"] = "TBool"
    value: bool


class TNull(BaseModel):
    kind: Literal["TNull"] = "TNull"


class TAttr(BaseModel):
    kind: Literal["TAttr"] = "TAttr"
    obj: Term  # type: ignore[name-defined]
    field: str


class TIndex(BaseModel):
    kind: Literal["TIndex"] = "TIndex"
    obj: Term  # type: ignore[name-defined]
    index: Term  # type: ignore[name-defined]


class THole(BaseModel):
    """Undecidable term."""

    kind: Literal["THole"] = "THole"
    hint: str


def _term_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "THole")
    return getattr(v, "kind", "THole")


Term = Annotated[
    Union[
        Annotated[TVar, Tag("TVar")],
        Annotated[TStr, Tag("TStr")],
        Annotated[TNum, Tag("TNum")],
        Annotated[TBool, Tag("TBool")],
        Annotated[TNull, Tag("TNull")],
        Annotated[TAttr, Tag("TAttr")],
        Annotated[TIndex, Tag("TIndex")],
        Annotated[THole, Tag("THole")],
    ],
    Discriminator(_term_discriminator),
]

TAttr.model_rebuild()
TIndex.model_rebuild()

# ---- Pred (predicate AST) ------------------------------------------------


class PTrue(BaseModel):
    kind: Literal["PTrue"] = "PTrue"


class PFalse(BaseModel):
    kind: Literal["PFalse"] = "PFalse"


class PNot(BaseModel):
    kind: Literal["PNot"] = "PNot"
    pred: Pred  # type: ignore[name-defined]


class PAnd(BaseModel):
    kind: Literal["PAnd"] = "PAnd"
    items: list[Pred]  # type: ignore[name-defined]


class POr(BaseModel):
    kind: Literal["POr"] = "POr"
    items: list[Pred]  # type: ignore[name-defined]


class PRel(BaseModel):
    kind: Literal["PRel"] = "PRel"
    op: CmpOp
    left: Term
    right: Term


class PCall(BaseModel):
    kind: Literal["PCall"] = "PCall"
    name: str
    args: dict[str, Term] = Field(default_factory=dict)


def _pred_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "PTrue")
    return getattr(v, "kind", "PTrue")


Pred = Annotated[
    Union[
        Annotated[PTrue, Tag("PTrue")],
        Annotated[PFalse, Tag("PFalse")],
        Annotated[PNot, Tag("PNot")],
        Annotated[PAnd, Tag("PAnd")],
        Annotated[POr, Tag("POr")],
        Annotated[PRel, Tag("PRel")],
        Annotated[PCall, Tag("PCall")],
    ],
    Discriminator(_pred_discriminator),
]

PNot.model_rebuild()
PAnd.model_rebuild()
POr.model_rebuild()

# ---- EvalContext ----------------------------------------------------------


class EvalContext(BaseModel):
    """Explicit evaluation context for predicate evaluation at a program point."""

    stmt_id: StmtId | None = None
    func_id: FuncId
    intrinsic: IntrinsicKind | None = None
    args: dict[str, Expr] = Field(default_factory=dict)
    effects: list[EffectKind] = Field(default_factory=list)
    locals: dict[str, Expr] = Field(default_factory=dict)
    globals: dict[str, Expr] = Field(default_factory=dict)


# ---- Gate -----------------------------------------------------------------


class Gate(BaseModel):
    """A gate (runtime check / assertion) derived from a policy."""

    id: GateId
    when: GateWhen
    predicate: Pred
    action: GateAction
    reason: str
    policies: list[PolicyId] = Field(default_factory=list)
    origin_blocks: list[BlockId] = Field(default_factory=list)


class GatedContract(BaseModel):
    """Stage 7 output: canonical contract with gates attached."""

    phase: Literal["gated"] = "gated"
    globals: list[GlobalDecl] = Field(default_factory=list)
    consts: list[ConstDecl] = Field(default_factory=list)
    functions: list[FunctionDef] = Field(default_factory=list)
    policies: list[PolicyIR] = Field(default_factory=list)
    function_entry_gates: dict[FuncId, list[Gate]] = Field(default_factory=dict)
    function_exit_gates: dict[FuncId, list[Gate]] = Field(default_factory=dict)
    callsite_gates: dict[StmtId, list[Gate]] = Field(default_factory=dict)
