"""Three-step enrichment: merge references, inline code, append unreferenced files."""

from __future__ import annotations

import re
from pathlib import Path

from .types import FileEntry

# Non-markdown, non-meta files eligible for inlining
_CODE_EXTENSIONS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".sh", ".bash", ".zsh",
    ".rb", ".go", ".rs", ".java", ".c", ".cpp", ".h", ".hpp",
    ".cs", ".php", ".swift", ".kt", ".r", ".R", ".sql",
    ".html", ".htm", ".css", ".scss", ".less",
    ".lua", ".pl", ".ex", ".exs", ".sol", ".vy",
}

_ALWAYS_SKIP = {"_meta.json", "SKILL.md"}

# Pattern for references to reference files in prose, e.g.:
#   "see references/wallet-and-transactions.md"
#   "See `references/messaging.md`"
_REF_LINK_RE = re.compile(
    r"`?references/([A-Za-z0-9_.-]+\.md)`?",
    re.IGNORECASE,
)


def _is_code_file(path: str) -> bool:
    return Path(path).suffix.lower() in _CODE_EXTENSIONS


def _is_reference_md(path: str) -> bool:
    return path.startswith("references/") and path.endswith(".md")


def _read_file(skill_dir: Path, rel_path: str) -> str | None:
    fp = skill_dir / rel_path
    if not fp.is_file():
        return None
    try:
        return fp.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def _language_tag(rel_path: str) -> str:
    from .file_inventory import EXTENSION_TO_LANGUAGE
    ext = Path(rel_path).suffix.lower()
    return EXTENSION_TO_LANGUAGE.get(ext, "")


def enrich(
    skill_dir: Path,
    skill_md_body: str,
    file_inventory: list[FileEntry],
) -> tuple[str, list[FileEntry]]:
    """Produce the enriched markdown and update file_inventory dispositions.

    Three steps (all deterministic):
      1. Inline reference markdown at link sites (or append if unlinked).
      2. Inline code files at first mention (or append if unreferenced).
      3. Append any remaining unreferenced non-excluded files.

    Returns (enriched_md, updated_inventory).
    """
    inventory = {e.path: e for e in file_inventory}
    text = skill_md_body
    inlined_refs: set[str] = set()
    inlined_code: set[str] = set()

    # -- Step 1: Merge references/*.md -----------------------------------------
    ref_files = [
        e.path for e in file_inventory
        if _is_reference_md(e.path) and e.disposition != "excluded"
    ]

    for ref_path in ref_files:
        basename = ref_path.split("/", 1)[1]  # e.g. "messaging.md"
        pattern = re.compile(
            r"(.*`?references/" + re.escape(basename) + r"`?.*)",
            re.IGNORECASE,
        )
        match = pattern.search(text)
        content = _read_file(skill_dir, ref_path)
        if content is None:
            continue

        if match:
            insert_point = match.end()
            inline_block = (
                f"\n\n<!-- [inlined reference: {ref_path}] -->\n"
                f"{content.strip()}\n"
                f"<!-- [/inlined reference] -->\n"
            )
            text = text[:insert_point] + inline_block + text[insert_point:]
            inventory[ref_path] = inventory[ref_path].model_copy(
                update={"disposition": "inlined_at_reference"}
            )
        else:
            title = Path(basename).stem.replace("-", " ").replace("_", " ").title()
            text += f"\n\n## [Reference: {basename}]\n\n{content.strip()}\n"
            inventory[ref_path] = inventory[ref_path].model_copy(
                update={"disposition": "inlined_as_reference"}
            )
        inlined_refs.add(ref_path)

    # -- Step 2: Inline code files at reference points -------------------------
    code_files = [
        e.path for e in file_inventory
        if _is_code_file(e.path)
        and e.disposition != "excluded"
        and e.path not in _ALWAYS_SKIP
    ]

    basenames: dict[str, list[str]] = {}
    for cf in code_files:
        bn = Path(cf).name
        basenames.setdefault(bn, []).append(cf)

    for cf in code_files:
        if cf in inlined_code:
            continue

        bn = Path(cf).name
        full_match = cf in text
        basename_match = bn in text and len(basenames.get(bn, [])) == 1

        if full_match or basename_match:
            search_term = cf if full_match else bn
            idx = text.find(search_term)
            if idx == -1:
                continue

            line_end = text.find("\n", idx)
            if line_end == -1:
                line_end = len(text)

            content = _read_file(skill_dir, cf)
            if content is None:
                continue

            lang = _language_tag(cf)
            inline_block = (
                f"\n\n<!-- [inlined: {cf}] -->\n"
                f"```{lang}\n"
                f"{content.strip()}\n"
                f"```\n"
                f"<!-- [/inlined: {cf}] -->\n"
            )
            text = text[:line_end] + inline_block + text[line_end:]
            inventory[cf] = inventory[cf].model_copy(
                update={"disposition": "inlined_at_reference"}
            )
            inlined_code.add(cf)

    # -- Step 3: Append unreferenced files -------------------------------------
    unreferenced = []
    for e in file_inventory:
        if e.path in _ALWAYS_SKIP:
            continue
        if e.disposition == "excluded":
            continue
        if e.path in inlined_refs or e.path in inlined_code:
            continue
        if _is_reference_md(e.path):
            continue  # already handled in step 1
        if e.language in ("json", "yaml", "toml", "ini", "csv", "text", "env", "unknown"):
            # Config/data files -- not code, not references; still append for completeness
            pass
        unreferenced.append(e.path)

    if unreferenced:
        text += "\n\n## [Unreferenced Files]\n"
        for uf in unreferenced:
            content = _read_file(skill_dir, uf)
            if content is None:
                continue
            lang = _language_tag(uf)
            text += (
                f"\n### {uf}\n\n"
                f"```{lang}\n"
                f"{content.strip()}\n"
                f"```\n"
            )
            inventory[uf] = inventory[uf].model_copy(
                update={"disposition": "appended"}
            )

    # Mark SKILL.md itself
    if "SKILL.md" in inventory:
        inventory["SKILL.md"] = inventory["SKILL.md"].model_copy(
            update={"disposition": "inlined_at_reference"}
        )

    updated_inventory = [inventory[e.path] for e in file_inventory]
    return text, updated_inventory
