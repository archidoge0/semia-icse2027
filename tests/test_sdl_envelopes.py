"""Provider-neutral response framing, including review-to-repair transitions."""
import os
import unittest
from unittest.mock import patch

from semia_audit import llm
from semia_audit.stage2_facts import prompts, synthesize
from semia_audit.stage2_facts.extract import extract_dl_source
from semia_audit.stage2_facts.patch import PatchError

BASE = '''#include "../skill_dl_static_analysis.dl"
// Related text: Read the directory.
action("list","llm").
call("read", "list").
effect("read", "fs_read").'''
EDIT = 'effect("read", "tool_exec").'


class EnvelopeTests(unittest.TestCase):
    def test_outside_text_is_inert_and_payload_is_raw(self):
        raw = 'ctrl_condition("a", "b", "0 < count && count > 5").'
        response = f'Draft:\n```datalog\nignored("x").\n```\n<patch>\r\n{raw}\r\n</patch>\nDone.'
        self.assertEqual(extract_dl_source(response, expected="patch"), raw)
        self.assertEqual(extract_dl_source(f"Notes <sdl>{BASE}</sdl> end"), BASE)

    def test_reject_ambiguous_or_missing_frames(self):
        for tag, other in (("sdl", "patch"), ("patch", "sdl")):
            valid = f"<{tag}>body</{tag}>"
            wrong = f"<{other}>other</{other}>"
            for response in ("", BASE, f"```datalog\n{BASE}\n```", wrong,
                             valid + valid, wrong + valid, valid + wrong,
                             f"<{tag}> {wrong} </{tag}>", f"<{tag}>{valid}</{tag}>",
                             f"<{tag}>body", f"body</{tag}>", f"<{tag}>\n </{tag}>",
                             f"<{tag}>body</{other}>", f"<{tag} id='x'>body</{tag}>",
                             f"</{tag}>{valid}", valid + f"<{tag}>", valid.upper()):
                with self.subTest(tag=tag, response=response), self.assertRaises(PatchError):
                    extract_dl_source(response, expected=tag)

    def test_each_backend_uses_the_same_mode_contract(self):
        routes = {"anthropic": "_chat_anthropic", "openai": "_chat_openai",
                  "openai-responses": "_chat_openai_responses", "kimi": "_chat_kimi"}
        system = prompts.build_system_prompt()
        self.assertNotIn("```", system)
        for provider, route in routes.items():
            replies = [f"Notes\n<sdl>{BASE}</sdl>", f"Review\n<patch>{EDIT}</patch>",
                       "<patch>// NO_CHANGE</patch>", f"<sdl>{BASE}</sdl>", f"<sdl>{BASE}</sdl>"]
            with self.subTest(provider=provider), patch.dict(
                os.environ, {"SEMIA_AUDIT_LLM_PROVIDER": provider}
            ), patch.object(llm, route, side_effect=replies) as transport:
                def run(source):
                    return synthesize._run_iteration(
                        system_prompt=system, skill_document="Read the directory.",
                        current_facts=source, current_score=None, max_retries=1,
                        iteration=int(source is not None), verbose=False,
                    )

                self.assertEqual(run(None), (BASE, 1))
                merged, attempts = run(BASE)
                self.assertEqual(attempts, 1)
                self.assertIn(EDIT, merged)
                self.assertNotIn("<patch>", merged)
                self.assertEqual(run(BASE), (BASE, 1))
                # A full file in review must trigger repair, not bypass patch validation.
                self.assertEqual(run(BASE), (BASE, 2))
                self.assertEqual(transport.call_count, 5)
                for sent, expected in zip(transport.call_args_list, ("sdl", "patch", "patch", "patch", "sdl")):
                    instruction = llm.join_content(sent.args[0][-1]["content"])
                    self.assertIn(f"<{expected}>", instruction)
                    self.assertNotIn("```", instruction)

    def test_never_searches_for_an_acceptable_alternative(self):
        for bad in [f"<patch>{BASE}</patch>", f"<patch>{EDIT}</patch><patch>// NO_CHANGE</patch>",
                    f"<patch>```datalog\n{EDIT}\n```</patch>", "<patch>// REMOVE: value(\"missing\").</patch>"]:
            with self.subTest(bad=bad), patch.object(llm, "chat_completion", return_value=bad):
                result = synthesize._run_iteration(
                    system_prompt="test", skill_document="Read the directory.",
                    current_facts=BASE, current_score=None, max_retries=0,
                    iteration=1, verbose=False,
                )
                self.assertEqual(result, (None, 1))
