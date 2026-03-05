"""Cross-stage types for the semia-audit pipeline.

Types used by two or more stages.  Stage-specific types live in their
respective ``stage*/types.py`` modules.
"""

from __future__ import annotations

from typing import Annotated, Any, Literal, Union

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
    "on_session_start",
    "on_heartbeat",
    "on_message",
    "workflow",
    "trigger",
    "cron",
    "webhook",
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
    origin: Origin


# ---------------------------------------------------------------------------
# StmtIR types (Stage 4+)
# ---------------------------------------------------------------------------

StmtId = str
FuncId = str

# ---- Expr (expression) variants ------------------------------------------


class EVar(BaseModel):
    kind: Literal["EVar"] = "EVar"
    name: str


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


def _expr_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "EHole")
    return getattr(v, "kind", "EHole")


Expr = Annotated[
    Union[
        Annotated[EVar, Tag("EVar")],
        Annotated[EStr, Tag("EStr")],
        Annotated[ENum, Tag("ENum")],
        Annotated[EBool, Tag("EBool")],
        Annotated[ENull, Tag("ENull")],
        Annotated[EHole, Tag("EHole")],
        Annotated[EDict, Tag("EDict")],
        Annotated[ETuple, Tag("ETuple")],
    ],
    Discriminator(_expr_discriminator),
]

# ---- Stmt (statement) variants -------------------------------------------


class SNote(BaseModel):
    """Non-executable annotation kept for traceability."""

    kind: Literal["SNote"] = "SNote"
    id: StmtId
    origin: Origin
    text: str


class SCall(BaseModel):
    """External / intrinsic call (not yet normalised in Stage 4)."""

    kind: Literal["SCall"] = "SCall"
    id: StmtId
    origin: Origin
    intrinsic: str
    args: dict[str, Expr]
    effects: list[str] = Field(default_factory=list)
    summary: str = ""


class SLet(BaseModel):
    kind: Literal["SLet"] = "SLet"
    id: StmtId
    origin: Origin
    target: str
    value: Expr


class SAssign(BaseModel):
    kind: Literal["SAssign"] = "SAssign"
    id: StmtId
    origin: Origin
    target: str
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
    var: str
    iterable: Expr
    body: list[Stmt]  # type: ignore[name-defined]  # forward ref


class STry(BaseModel):
    kind: Literal["STry"] = "STry"
    id: StmtId
    origin: Origin
    body: list[Stmt]  # type: ignore[name-defined]  # forward ref
    except_body: list[Stmt] = Field(default_factory=list)  # type: ignore[name-defined]


class SReturn(BaseModel):
    kind: Literal["SReturn"] = "SReturn"
    id: StmtId
    origin: Origin
    value: Expr


class SAssert(BaseModel):
    kind: Literal["SAssert"] = "SAssert"
    id: StmtId
    origin: Origin
    pred: Expr
    message: str


def _stmt_discriminator(v: Any) -> str:
    if isinstance(v, dict):
        return v.get("kind", "SNote")
    return getattr(v, "kind", "SNote")


Stmt = Annotated[
    Union[
        Annotated[SNote, Tag("SNote")],
        Annotated[SCall, Tag("SCall")],
        Annotated[SLet, Tag("SLet")],
        Annotated[SAssign, Tag("SAssign")],
        Annotated[SIf, Tag("SIf")],
        Annotated[SWhile, Tag("SWhile")],
        Annotated[SForEach, Tag("SForEach")],
        Annotated[STry, Tag("STry")],
        Annotated[SReturn, Tag("SReturn")],
        Annotated[SAssert, Tag("SAssert")],
    ],
    Discriminator(_stmt_discriminator),
]

# Rebuild models that have forward-ref fields
EDict.model_rebuild()
ETuple.model_rebuild()
SIf.model_rebuild()
SWhile.model_rebuild()
SForEach.model_rebuild()
STry.model_rebuild()


# ---------------------------------------------------------------------------
# Contract types (Stage 4+)
# ---------------------------------------------------------------------------


class FunctionDef(BaseModel):
    """One function in the contract, bound to a procedure region."""

    id: FuncId
    name: str
    trigger: TriggerKind
    body: list[Stmt]
    origin_region: RegionId


class RoughContract(BaseModel):
    """Stage 4 output: rough contract skeleton (one function per region)."""

    phase: Literal["rough"] = "rough"
    globals: list[dict[str, Any]] = Field(default_factory=list)
    consts: list[dict[str, Any]] = Field(default_factory=list)
    functions: list[FunctionDef] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Canonical contract types (Stage 5+)
# ---------------------------------------------------------------------------


class IntrinsicSig(BaseModel):
    """Canonical name for an external action: ``namespace.op``."""

    namespace: str
    op: str

    def __str__(self) -> str:
        return f"{self.namespace}.{self.op}"


EffectKind = Literal[
    "IO_NETWORK",
    "WALLET_TX",
    "AGENT_MSG",
    "IO_PROCESS",
    "READ_ENV",
    "STORAGE",
    "HUMAN_INTERACTION",
    "LOGGING",
]


class GlobalDecl(BaseModel):
    """A mutable global variable (e.g. secrets, runtime state)."""

    name: str
    value: Expr | None = None


class ConstDecl(BaseModel):
    """An immutable constant (e.g. BASE_URL, chain ids)."""

    name: str
    value: Expr


class CanonicalContract(BaseModel):
    """Stage 5 output: normalized contract with resolved intrinsics."""

    phase: Literal["canonical"] = "canonical"
    globals: list[GlobalDecl] = Field(default_factory=list)
    consts: list[ConstDecl] = Field(default_factory=list)
    functions: list[FunctionDef] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Policy types (Stage 6+)
# ---------------------------------------------------------------------------

PolicyId = str

Modality = Literal["MUST", "SHOULD", "MAY", "MUST_NOT"]

PolicyType = Literal[
    "approval",
    "secrecy",
    "rate_limit",
    "sandbox",
    "logging",
    "auth_required",
    "fail_closed",
    "scope_restriction",
    "other",
]


class PolicyIR(BaseModel):
    """A policy constraint extracted from document text or contract structure."""

    id: PolicyId
    modality: Modality
    policy_type: PolicyType
    text: str
    scope_functions: list[FuncId] = Field(default_factory=list)
    scope_intrinsics: list[str] = Field(default_factory=list)
    origin_blocks: list[BlockId] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Gate types (Stage 7+)
# ---------------------------------------------------------------------------

GateId = str

GateWhen = Literal["PRE", "POST", "AROUND"]

GateAction = Literal["BLOCK", "REQUIRE_HUMAN_APPROVAL", "WARN", "LOG"]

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


class PCall(BaseModel):
    kind: Literal["PCall"] = "PCall"
    name: str
    args: dict[str, Expr] = Field(default_factory=dict)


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
        Annotated[PCall, Tag("PCall")],
    ],
    Discriminator(_pred_discriminator),
]

PNot.model_rebuild()
PAnd.model_rebuild()
POr.model_rebuild()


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
