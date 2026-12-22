import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from types import SimpleNamespace as NS
from unittest.mock import patch

from semia_audit import llm


class EphoneRoutingTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict("os.environ", SEMIA_AUDIT_LLM_PROVIDER="anthropic", SEMIA_AUDIT_ANTHROPIC_MODEL="claude-opus-4-6",
                         SEMIA_AUDIT_ANTHROPIC_ENDPOINT="https://api.ephone.ai")
        env.start()
        self.addCleanup(env.stop)

    def stream(self, msg, request_id=None):
        class Stream(list):
            def __enter__(self):
                return self
            def __exit__(self, *args):
                pass
        stream = Stream([NS(type="message_start", message=NS(id=msg, model="reported-model", usage=None)),
                         NS(type="content_block_delta", delta=NS(type="text_delta", text="ok")),
                         NS(type="message_delta", delta=NS(stop_reason="end_turn"), usage=None)])
        stream.response = NS(headers={"X-Rixapi-Request-Id": request_id})
        return stream

    def send(self, msg, expected=None, request_id=None):
        def create(**kwargs):
            self.assertEqual(kwargs.get("extra_headers"), expected)
            return self.stream(msg, request_id)
        with patch.object(llm, "_get_anthropic_client", return_value=NS(messages=NS(create=create))):
            llm._chat_anthropic([], temperature=0, verbose=False)

    def test_update_fallback_reset_and_expiry(self):
        with llm.skill_routing():
            self.send("one", request_id="ignored")
            self.send(None, {"X-Response-Id": "one"}, "two")
            self.send("three", {"X-Request-Id": "two"})
            with patch.object(llm.time, "monotonic", return_value=llm.time.monotonic()+301):
                self.send("four")
            with patch.dict("os.environ", SEMIA_AUDIT_ANTHROPIC_ENDPOINT="https://api.ephone.ai.example.org"):
                self.send("ignored")
            self.send("five", {"X-Response-Id": "four"})
        with llm.skill_routing():
            self.send("six")
        self.assertIsNone(llm._route.get())

    def test_metrics_keep_routing_ids_private(self):
        messages = [{"role": "system", "content": "private system"},
                    {"role": "user", "content": ["private document", "seed"]}]
        sent = []

        def create(**kwargs):
            sent.append(kwargs)
            return self.stream("private-id")

        client = NS(messages=NS(create=create))
        with llm.skill_routing(), llm.capture_call_metrics() as calls:
            with patch.object(llm, "_get_anthropic_client", return_value=client):
                llm.chat_completion(messages, iteration=0, mode="seed")
                llm.chat_completion(messages + [{"role": "assistant", "content": "facts"},
                                                {"role": "user", "content": "review"}],
                                    iteration=1, mode="review")
        self.assertEqual(sent[0]["system"], sent[1]["system"])
        self.assertEqual(sent[0]["messages"][0], sent[1]["messages"][0])
        self.assertEqual(sent[1]["messages"][0]["content"][0]["cache_control"], {"type": "ephemeral"})
        self.assertEqual(calls[1]["message_count"], 4)
        self.assertEqual(calls[1]["iteration"], 1)
        self.assertEqual(calls[1]["mode"], "review")
        self.assertEqual(calls[0]["prefix_hash"], calls[1]["prefix_hash"])
        self.assertEqual(len(calls[0]["prefix_hash"]), 64)
        self.assertEqual(calls[1]["response_model"], "reported-model")
        self.assertIsNotNone(calls[1]["time_to_first_token"])
        self.assertEqual(calls[1]["routing_header"], "X-Response-Id")
        self.assertNotIn("private", repr(calls))

    def test_parallel_skills(self):
        barrier = Barrier(2)
        @llm.skill_routing()
        def skill(name):
            self.assertEqual(llm._route.get(), ())
            llm._remember_route("X-Response-Id", name)
            barrier.wait(timeout=3)
            return llm._route.get()[1]
        with ThreadPoolExecutor(2) as pool:
            self.assertEqual(list(pool.map(skill, ["a", "b"])), ["a", "b"])
