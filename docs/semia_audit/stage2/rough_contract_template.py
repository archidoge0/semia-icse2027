from dataclasses import dataclass
from typing import Any


# Template intent:
# - This file is a rough contract skeleton, not executable implementation.
# - The LLM should map document-grounded content into declarations below.
# - Each emitted element should keep the related document text near the element.
# - If something is unclear, prefer an UNKNOWN_* placeholder or Any.
# - Preserve ambiguity and document wording rather than prematurely normalizing
#   into analysis-oriented intrinsic categories.
# - Leave final effect taxonomy, data labels, and detector-facing conventions to
#   Stage 3.
# - Do not invent control flow, helper functions, or side effects.


@dataclass
class MessageX:
    """
    Related text:
    - Replace these bullets with sentences from the document that justify this
      message shape.

    Rules:
    - Define a named message class for every distinct message shape or role the
      document supports.
    - Do not use a generic fallback message. Every action must have a named,
      document-grounded message type.
    - Add fields only when they are explicitly grounded in the document.
    - If the schema is unclear, keep args/kwargs fields but still give the class
      a document-grounded name.
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


def policy_X(func):
    """
    Related text:
    - Replace these bullets with the exact or lightly normalized policy text
      from the document.

    Rules:
    - Emit a policy decorator only when the policy is clearly supported by the
      document.
    - Do not rewrite one policy type into another.
    - Keep unresolved scope or modality in the text instead of guessing.
    """

    return func


class RoughSkillContract:
    """
    Rough contract skeleton derived from the inlined skill document.

    Rules:
    - Add document-grounded globals, constants, actions, messages, and policy
      decorators.
    - Keep this file as a declarative contract view, not an implementation.
    - Each element should carry related text showing why it exists.
    """

    GLOBAL_X: Any
    """
    Related text:
    - Replace these bullets with sentences that justify this global variable.

    Rules:
    - Use document-grounded names when available.
    - If the exact type or value is unclear, use Any or UNKNOWN_*.
    """

    CONSTANT_Y: Any
    """
    Related text:
    - Replace these bullets with sentences that justify this constant.
    """

    UNKNOWN_GLOBAL_1: Any
    """
    Related text:
    - Use this pattern only when the document implies a global or constant but
      does not reveal a stable name, type, or value.
    """

    @policy_X
    def action_name(self, message: MessageX) -> None:
        """
        Related text:
        - Replace these bullets with the action-relevant sentences from the
          document.

        Unresolved:
        - Record any action details that remain unclear instead of inventing
          executable logic.

        Rules:
        - Represent each externally visible behavior as an action method.
        - Keep the method body skeletal unless the document gives a very clear
          contract-level step sequence.
        """

        pass

    def action_name_2(self, message: MessageX) -> None:
        """
        Related text:
        - Add more actions by repeating this pattern when the document supports
          additional externally visible behaviors.
        """

        pass
