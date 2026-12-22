"""Stage 2 response framing, shared by every model provider."""

import re
from typing import Literal

from .patch import PatchError

# These are reserved delimiters, not XML. Keep all SDL text (including
# comparison operators and arbitrary quotes) verbatim inside the envelope.
_TAG = re.compile(r"</?(?:sdl|patch)(?=[\s/>]|$)", re.IGNORECASE)


def extract_dl_source(response: str, *, expected: Literal["sdl", "patch"] = "sdl") -> str:
    """Require exactly one pair of the requested tags, with no nested frames."""
    opening, closing = f"<{expected}>", f"</{expected}>"
    tags = list(_TAG.finditer(response))
    if (len(tags) != 2 or not response.startswith(opening, tags[0].start())
            or not response.startswith(closing, tags[1].start())):
        raise PatchError(f"Expected exactly one {opening} ... {closing} pair, without other SDL or patch tags")
    payload = response[tags[0].start() + len(opening):tags[1].start()].strip()
    if not payload:
        raise PatchError(f"Empty {opening} response")
    return payload
