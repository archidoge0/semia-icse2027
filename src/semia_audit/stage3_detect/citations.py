"""Locate SDL quotation groups in a skill's inlined source document."""
from bisect import bisect_right
import re


def fact_key(text):
    """Ignore formatting between arguments, preserving whitespace in quoted values."""
    return "".join(re.findall(r'"(?:\\.|[^"\\])*"|[^\s"]+', text.strip().removesuffix(".")))


def source_index(skill_dir):
    """Consecutive quotations support a group of facts until the next citation or section."""
    related, index = [], {}
    used = False
    for line in (skill_dir / "stage2_skill_facts.dl").read_text().splitlines():
        s = line.strip()
        if s.startswith("// Related text:"):
            if used:
                related = []
            used = False
            related.append(s.removeprefix("// Related text:").strip())
        elif s.startswith(("// ===", "// ---", "#include")):
            # Incremental edits often begin a new section without a citation.
            related = []
        elif s and not s.startswith("//"):
            index.setdefault(fact_key(s), list(related))
            used = True
    return index


def code_mask(src_lines):
    inside, mask = False, []
    for line in src_lines:
        if line.strip().startswith("```"):
            inside = not inside
            mask.append(False)
        else:
            mask.append(inside)
    return mask


def best_line(key, src_lines, mask):
    """Among all lines containing key, prefer code lines, then non-heading body lines."""
    best = None
    for i, line in enumerate(src_lines, 1):
        if key in line:
            score = 2 * mask[i - 1] + (i > 5 and not line.lstrip().startswith("#"))
            if best is None or score > best[0]:
                best = (score, i, line.strip()[:160])
    return best[1:] if best else None


def normalize(text):
    """Use the same Markdown and whitespace normalization as semantic coverage."""
    return " ".join(re.sub(r"[*_`#>|]", "", text.lower()).split())


class SourceLocator:
    """Map normalized spans back to the original one-based source lines."""

    def __init__(self, lines, mask):
        self.lines = lines
        self.mask = mask
        self.starts = []
        self.numbers = []
        parts = []
        offset = 0
        for number, line in enumerate(lines, 1):
            part = normalize(line)
            if part:
                self.starts.append(offset)
                self.numbers.append(number)
                parts.append(part)
                offset += len(part) + 1
        self.source = " ".join(parts)
        self.cache = {}

    def _match(self, quote):
        # Prefer a verbatim source line, then a full normalized span across lines.
        exact = best_line(quote, self.lines, self.mask)
        if exact:
            return [exact[0]], False
        key = normalize(quote)
        if not key:
            return [], False
        start = self.source.find(key)
        length = len(key)
        partial = start < 0
        if partial:
            # Find the longest shared span, requiring at least 12 characters.
            low, high = 12, len(key) - 1
            while low <= high:
                size = (low + high) // 2
                for i in range(len(key) - size + 1):
                    pos = self.source.find(key[i:i + size])
                    if pos >= 0:
                        start, length = pos, size
                        low = size + 1
                        break
                else:
                    high = size - 1
            if start < 0:
                return [], False
        first = bisect_right(self.starts, start) - 1
        end = bisect_right(self.starts, start + length - 1)
        return self.numbers[first:end], partial

    def locate(self, texts):
        hits = {}
        for text in texts:
            if not text:
                continue
            if text not in self.cache:
                self.cache[text] = self._match(text)
            numbers, partial = self.cache[text]
            for number in numbers:
                hits[number] = partial and hits.get(number, True)
        return hits
