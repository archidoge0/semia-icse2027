# Stage 1: Inline Markdown

## Purpose

`Stage 1` reads a raw skill directory, builds a single inlined markdown view of
the skill, records provenance, and copies the remaining original files into the
per-skill output bundle.

## Input

- skill directory at `resources/skills/skills/{owner}/{slug}/`
- primary skill markdown document inside that directory
- eligible markdown references reachable from the primary skill markdown
- all remaining original source files for bundle copy-through

## Output

- `output/{owner}__{slug}/stage1_SKILLS_INLINED.md`
- `output/{owner}__{slug}/stage1_metadata.json`
- copied original files for all source files other than the primary inlined
  skill markdown, preserving their relative paths

## Input Contract

- The stage reads only the source skill directory.
- The stage treats the primary skill markdown as the only inlining root.
- Non-primary files are either inlined, appended, copied through, or marked with
  an explicit disposition in `file_inventory`.

## Output Contract

- `stage1_SKILLS_INLINED.md` is the only Stage 1 artifact consumed by `Stage 2`.
- `stage1_metadata.json` is the provenance artifact for Stage 1 output.
- Copied source files preserve original paths for inspection and path fidelity.

## Processing

1. Enumerate files and build `file_inventory`.
2. Identify the primary skill markdown document.
3. Parse front matter.
4. Inline eligible markdown content at reference sites.
5. Append unreferenced markdown files that are still in scope.
6. Produce `source_map` and `source_hash`.
7. Write `stage1_SKILLS_INLINED.md` and `stage1_metadata.json`.
8. Copy the remaining original files into the same output bundle while
   preserving their original relative paths and filenames.

## Postconditions

- `stage1_SKILLS_INLINED.md` contains markdown text only.
- `stage1_metadata.json` records at least `source_map`, `source_hash`, and
  `file_inventory`.
- Every candidate file has an explicit disposition in `file_inventory`.
- Every copied source file remains addressable by its original relative path.

## Maintenance Rules

- Stage 1 must remain deterministic.
- Any new filtering rule must update `file_inventory` semantics at the same
  time.
- Any synthetic text must remain traceable in `source_map`.
- The source copy path-preservation rule is part of the output contract.
