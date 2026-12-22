"""Offline prompt contract checks. All provider transports are mocked."""
import os
import unittest
from unittest.mock import patch

from ablation_study import prompts as judge
from semia_audit import labels, llm
from semia_audit.stage2_facts import prompts
from semia_audit.stage2_facts.scorer import score
from semia_audit.stage2_facts.synthesize import _format_score_feedback


class AnnotationPromptTests(unittest.TestCase):
    def test_provenance_and_implicit_flows_are_shared(self):
        for system in (prompts.build_system_prompt(), judge.build_system_prompt()):
            rules = " ".join(system.split())
            for phrase in ("hosting brand or installation instruction alone is insufficient",
                           "RPC endpoint or intermediary", "fetched bytes are distinct values",
                           "state produced by navigation", "external entry distinct from startup",
                           "response challenges into signing"):
                self.assertIn(phrase, rules)
        self.assertIn("locator, fetched result and execution", prompts.USER_PROMPT_TEMPLATE)
        self.assertIn("beyond the presence of a URL", prompts.REVIEW_PROMPT_TEMPLATE)
        self.assertIn("producer still feeds its consumer", prompts.RETRY_PROMPT_TEMPLATE)

    def test_feedback_uses_the_scored_gaps(self):
        result = score('''action("task","llm").
action("empty","llm").
action("single","llm").
call("alone","single").
call("read","task").
call("send","task").
call("orphan","task").
ctrl("read","send").
value("payload","ordinary").
value("dest","unknown").
data("read","payload").
data("payload","send").
data("dest","send").
target("send","dest","dynamic","remote").''', [])
        self.assertEqual(result.unsupplied_inputs, (("dest", "send"),))
        self.assertEqual(result.dataflow_coherence, 0.5)
        self.assertEqual(result.empty_actions, ("empty",))
        self.assertEqual(result.unlinked_calls, ("orphan",))
        self.assertAlmostEqual(result.completeness, 2/3)
        feedback = _format_score_feedback(result)
        for text in ("dest -> send", "empty", "orphan"):
            self.assertIn(text, feedback)
        self.assertNotIn("payload", feedback)

    def test_guide_scopes(self):
        extraction = prompts.build_system_prompt()
        direct = judge.build_system_prompt()
        for prompt in (extraction, direct):
            self.assertEqual(prompt.count(labels.BEHAVIOR_RULES), 1)
            self.assertNotIn("skill_id,labels,evidence,notes", prompt)
        for name, definition in labels.LABEL_DEFINITIONS.items():
            self.assertIn(name, direct)
            self.assertIn(definition, direct)
            self.assertNotIn(name, extraction)
        for prompt in (extraction, direct):
            self.assertIn("explicit, skill-wide security commitment", prompt)
            self.assertNotIn("purpose description counts as a behavioral commitment", prompt)
        self.assertIn("quote the actual promise", extraction)
        self.assertIn("explicit user-facing promise", prompts.REVIEW_PROMPT_TEMPLATE)

    def test_execution_and_confidentiality_vocabulary(self):
        for system in (prompts.build_system_prompt(), judge.build_system_prompt()):
            for term in ("tool_exec", "inline_exec", "dynamic_exec", "private_data",
                         "undeclared_secret", "declared_secret", "credential_store"):
                self.assertIn(f"`{term}`", system)
            for text in (system, prompts.REVIEW_PROMPT_TEMPLATE, prompts.RETRY_PROMPT_TEMPLATE):
                for old in ("cmd_exec", "code_eval", '"sensitive"', "`sensitive`"):
                    self.assertNotIn(old, text)

    def test_provider_dispatch_preserves_shared_definitions(self):
        system = prompts.build_system_prompt()
        self.assertIn("implicit data dependencies", system)
        self.assertLess(len(system), 30000)
        self.assertIn("implicit data dependencies", prompts.REVIEW_PROMPT_TEMPLATE)
        self.assertIn("implicit data dependencies", prompts.RETRY_PROMPT_TEMPLATE)
        for phrase in ("submitted form", "stored message", "edited records",
                       "automatic capture", "signing output", "control order"):
            self.assertIn(phrase, prompts.USER_PROMPT_TEMPLATE)
        self.assertIn("inventory documented operations", prompts.USER_PROMPT_TEMPLATE)
        self.assertIn("For each distinct operation", system)
        self.assertIn("Preserve distinct operations", prompts.RETRY_PROMPT_TEMPLATE)
        document = prompts.SKILL_DOCUMENT_TEMPLATE.format(skill_document="Example task")
        review = prompts.REVIEW_PROMPT_TEMPLATE.format(current_facts="example", score_feedback="example")
        retry = prompts.RETRY_PROMPT_TEMPLATE.format(error="example")
        routes = {
            "anthropic": "_chat_anthropic",
            "openai": "_chat_openai",
            "openai-responses": "_chat_openai_responses",
            "kimi": "_chat_kimi",
        }
        for provider, route in routes.items():
            with self.subTest(provider=provider), patch.dict(
                os.environ, {"SEMIA_AUDIT_LLM_PROVIDER": provider}
            ), patch.object(llm, route, return_value="mock") as transport:
                for instruction in (prompts.USER_PROMPT_TEMPLATE, review):
                    messages = [
                        {"role": "system", "content": system},
                        {"role": "user", "content": [document, instruction]},
                    ]
                    for suffix in ([], [{"role": "assistant", "content": "bad"},
                                        {"role": "user", "content": retry}]):
                        llm.chat_completion(messages + suffix)
                        sent = transport.call_args.args[0]
                        self.assertEqual(sent[0]["content"], system)
                        self.assertEqual(llm.join_content(sent[1]["content"]), document + instruction)
                        self.assertEqual(sent[2:], suffix)
