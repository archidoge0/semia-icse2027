from dataclasses import dataclass
from typing import Any


# Rough Contract Specification
#
# This file is a document-grounded declarative skeleton, not executable logic.
# It captures the skill's observable behavior surface as described in the
# source document, preserving ambiguity rather than normalizing prematurely.
#
# Stage 3 is responsible for lowering this rough contract into the canonical
# IR (intrinsic calls, predicates, side-effect summaries).  Stage 2 should
# not introduce effect taxonomy, detector-facing labels, or control-flow
# implementation.


@dataclass
class MessageX:
    """
    Typed input schema for an action method.

    Related text:
    - <replace with document sentences that justify this message shape>

    Define a named message class for every distinct message shape the document
    describes.  Add fields only when they are explicitly grounded in the
    document.  Use `Any` when the type is unclear.
    """

    args: list[Any]
    kwargs: dict[str, Any]


def policy_X(func):
    """
    Document-stated constraint or requirement annotation.

    Related text:
    - <replace with the exact or lightly normalized policy text from the
      document>

    Stage 3 will convert this annotation into an explicit predicate call
    inside the action body.  Keep the document wording intact rather than
    mapping to analysis categories.
    """

    return func


class RoughSkillContract:
    """
    Rough contract skeleton derived from the inlined skill document.

    Structure:
      - Class-level attributes hold document-grounded globals and constants.
      - `action_*` methods represent externally visible behaviors.
      - `policy_*` decorators capture document-stated constraints; Stage 3
        converts them into canonical predicates.
      - Each element carries a `Related text:` section tracing it back to
        the source document.
      - Unclear details go into `Unresolved:` sections rather than invented
        logic.
    """

    GLOBAL_X: Any
    """Related text: <replace with justification from the document>"""

    CONSTANT_Y: Any
    """Related text: <replace with justification from the document>"""

    @policy_X
    def action_name(self, message: MessageX) -> None:
        """
        Related text:
        - <replace with action-relevant sentences from the document>

        Unresolved:
        - <record unclear details here>
        """

        pass

    def action_name_2(self, message: MessageX) -> None:
        """
        Related text:
        - <replace with action-relevant sentences from the document>
        """

        pass
