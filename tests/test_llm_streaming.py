"""Regression tests for LLM streaming fixes.

Covers:
  - _iter_lines_from_bytes: O(1) amortized line splitting from byte chunks
  - _iter_sse_events: SSE event parsing
  - _extract_usage_from_completed: tail-only regex extraction
  - _get_httpx_client: client caching and cleanup
  - _chat_openai_responses: end-to-end streaming with mock httpx
"""

from __future__ import annotations

import os
import sys
from types import SimpleNamespace
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from semia_audit import llm


class IterLinesFromBytesTests(unittest.TestCase):
    """Test _iter_lines_from_bytes handles various chunking patterns."""

    def _make_resp(self, chunks: list[bytes]):
        """Create a mock httpx response with iter_bytes returning chunks."""
        resp = mock.MagicMock()
        resp.iter_bytes.return_value = iter(chunks)
        return resp

    def test_single_chunk_multiple_lines(self) -> None:
        resp = self._make_resp([b"line1\nline2\nline3\n"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["line1", "line2", "line3"])

    def test_line_split_across_chunks(self) -> None:
        resp = self._make_resp([b"hel", b"lo\nwor", b"ld\n"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["hello", "world"])

    def test_no_trailing_newline(self) -> None:
        resp = self._make_resp([b"abc\ndef"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["abc", "def"])

    def test_empty_lines_preserved(self) -> None:
        resp = self._make_resp([b"a\n\nb\n"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["a", "", "b"])

    def test_large_line_in_many_small_chunks(self) -> None:
        """Simulates the response.completed scenario: one long line in many chunks."""
        payload = b"x" * 100_000
        chunk_size = 100
        chunks = [payload[i:i + chunk_size] for i in range(0, len(payload), chunk_size)]
        chunks.append(b"\n")
        resp = self._make_resp(chunks)
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(len(lines), 1)
        self.assertEqual(len(lines[0]), 100_000)

    def test_empty_response(self) -> None:
        resp = self._make_resp([])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, [])

    def test_single_newline(self) -> None:
        resp = self._make_resp([b"\n"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, [""])

    def test_crlf_lines_have_no_carriage_return(self) -> None:
        resp = self._make_resp([b"data: one\r\n\r\ndata: two\r\n\r\n"])
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["data: one", "", "data: two", ""])

    def test_oversized_line_is_discarded_without_losing_following_event(self) -> None:
        oversized = b"data: " + b"x" * (llm._MAX_SSE_LINE_BYTES + 1) + b"\n"
        resp = self._make_resp(
            [oversized[:1024], oversized[1024:], b"event: ping\ndata: {}\n\n"]
        )
        lines = list(llm._iter_lines_from_bytes(resp))
        self.assertEqual(lines, ["event: ping", "data: {}", ""])


class IterSseEventsTests(unittest.TestCase):
    """Test _iter_sse_events parses SSE stream correctly."""

    def test_basic_events(self) -> None:
        lines = [
            "event: delta",
            'data: {"text": "hello"}',
            "",
            "event: done",
            "data: {}",
            "",
        ]
        events = list(llm._iter_sse_events(iter(lines)))
        self.assertEqual(len(events), 2)
        self.assertEqual(events[0], ("delta", '{"text": "hello"}'))
        self.assertEqual(events[1], ("done", "{}"))

    def test_event_without_type(self) -> None:
        lines = ['data: {"x": 1}', ""]
        events = list(llm._iter_sse_events(iter(lines)))
        self.assertEqual(events, [("", '{"x": 1}')])

    def test_multi_line_data(self) -> None:
        lines = [
            "event: msg",
            "data: line1",
            "data: line2",
            "",
        ]
        events = list(llm._iter_sse_events(iter(lines)))
        self.assertEqual(events, [("msg", "line1\nline2")])

    def test_trailing_event_without_blank_line(self) -> None:
        lines = ["event: final", "data: last"]
        events = list(llm._iter_sse_events(iter(lines)))
        self.assertEqual(events, [("final", "last")])

    def test_ignores_non_sse_lines(self) -> None:
        lines = [
            ": comment",
            "event: x",
            "id: 123",
            "data: val",
            "",
        ]
        events = list(llm._iter_sse_events(iter(lines)))
        self.assertEqual(events, [("x", "val")])

    def test_empty_stream(self) -> None:
        events = list(llm._iter_sse_events(iter([])))
        self.assertEqual(events, [])


class ExtractUsageTests(unittest.TestCase):
    """Test _extract_usage_from_completed regex extraction."""

    def test_extracts_from_small_json(self) -> None:
        raw = '{"usage": {"input_tokens": 1234, "output_tokens": 567}}'
        inp, out = llm._extract_usage_from_completed(raw)
        self.assertEqual(inp, 1234)
        self.assertEqual(out, 567)

    def test_extracts_from_tail_of_large_json(self) -> None:
        """Usage block is near the end; function should scan the last 2KB."""
        padding = "x" * 100_000
        raw = f'{{"instructions": "{padding}", "usage": {{"input_tokens": 9999, "output_tokens": 4444}}}}'
        inp, out = llm._extract_usage_from_completed(raw)
        self.assertEqual(inp, 9999)
        self.assertEqual(out, 4444)

    def test_returns_zeros_when_missing(self) -> None:
        raw = '{"response": "no usage here"}'
        inp, out = llm._extract_usage_from_completed(raw)
        self.assertEqual(inp, 0)
        self.assertEqual(out, 0)


class ChatAnthropicSdkStreamTests(unittest.TestCase):
    """The SDK raw event iterator must not use its accumulating helper."""

    @staticmethod
    def _client(events):
        manager = mock.MagicMock()
        manager.__enter__.return_value = iter(events)
        manager.__exit__.return_value = False
        client = mock.MagicMock()
        client.messages.create.return_value = manager
        return client

    def test_discards_thinking_and_returns_text(self) -> None:
        client = self._client([
            SimpleNamespace(
                type="message_start",
                message=SimpleNamespace(
                    usage=SimpleNamespace(
                        input_tokens=12,
                        cache_read_input_tokens=0,
                        cache_creation_input_tokens=0,
                    )
                ),
            ),
            SimpleNamespace(
                type="content_block_delta",
                delta=SimpleNamespace(type="thinking_delta", thinking="private"),
            ),
            SimpleNamespace(
                type="content_block_delta",
                delta=SimpleNamespace(type="text_delta", text="hello"),
            ),
            SimpleNamespace(
                type="message_delta",
                delta=SimpleNamespace(stop_reason="end_turn"),
                usage=SimpleNamespace(output_tokens=7),
            ),
        ])
        env = {
            "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
            "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "test-key",
            "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example/anthropic",
            "SEMIA_AUDIT_LLM_MAX_RETRIES": "0",
        }
        with mock.patch.dict(os.environ, env, clear=True):
            with mock.patch.object(llm, "_get_anthropic_client", return_value=client):
                with llm.capture_call_metrics() as calls:
                    result = llm.chat_completion([], temperature=0, verbose=False)

        self.assertEqual(result, "hello")
        self.assertEqual(calls[0]["input_tokens"], 12)
        self.assertEqual(calls[0]["output_tokens"], 7)
        kwargs = client.messages.create.call_args.kwargs
        self.assertIs(kwargs["stream"], True)
        self.assertEqual(kwargs["model"], "deepseek-v4-pro")
        self.assertEqual(kwargs["extra_body"], {"temperature": 0})

    def test_merges_cumulative_usage_from_stream_deltas(self) -> None:
        client = self._client([
            SimpleNamespace(type="message_start", message=SimpleNamespace(
                usage=SimpleNamespace(input_tokens=12, cache_creation_input_tokens=50))),
            SimpleNamespace(type="content_block_delta",
                            delta=SimpleNamespace(type="text_delta", text="hello")),
            SimpleNamespace(type="message_delta", delta=SimpleNamespace(),
                            usage=SimpleNamespace(input_tokens=4, output_tokens=3,
                                                  cache_read_input_tokens=50,
                                                  cache_creation_input_tokens=0)),
            SimpleNamespace(type="message_delta", delta=SimpleNamespace(stop_reason="end_turn"),
                            usage=SimpleNamespace(input_tokens=None, output_tokens=7,
                                                  cache_read_input_tokens=None)),
        ])
        with mock.patch.dict(os.environ, {"SEMIA_AUDIT_ANTHROPIC_MODEL": "test"}, clear=True):
            with mock.patch.object(llm, "_get_anthropic_client", return_value=client):
                with llm.capture_call_metrics() as calls:
                    llm.chat_completion([])
        self.assertEqual(calls[0]["input_tokens"], 4)
        self.assertEqual(calls[0]["output_tokens"], 7)
        self.assertEqual(calls[0]["cache_read_input_tokens"], 50)
        self.assertEqual(calls[0]["cache_creation_input_tokens"], 0)

    def test_thinking_only_stream_reports_max_tokens(self) -> None:
        client = self._client([
            SimpleNamespace(
                type="message_start",
                message=SimpleNamespace(
                    usage=SimpleNamespace(
                        input_tokens=10,
                        cache_read_input_tokens=0,
                        cache_creation_input_tokens=0,
                    )
                ),
            ),
            SimpleNamespace(
                type="content_block_delta",
                delta=SimpleNamespace(type="thinking_delta", thinking="discard me"),
            ),
            SimpleNamespace(
                type="message_delta",
                delta=SimpleNamespace(stop_reason="max_tokens"),
                usage=SimpleNamespace(output_tokens=16384),
            ),
        ])
        env = {
            "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
            "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "test-key",
            "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example/anthropic",
            "SEMIA_AUDIT_LLM_MAX_RETRIES": "0",
        }
        with mock.patch.dict(os.environ, env, clear=True):
            with mock.patch.object(llm, "_get_anthropic_client", return_value=client):
                with self.assertRaisesRegex(RuntimeError, "empty content") as raised:
                    llm._chat_anthropic([], temperature=0, verbose=False)

        self.assertEqual(raised.exception.stream_diagnostics["stop_reason"], "max_tokens")
        self.assertEqual(
            raised.exception.stream_diagnostics["delta_types"], ["thinking_delta"]
        )

    def test_handles_nested_token_details(self) -> None:
        raw = (
            '{"usage": {"input_tokens": 500, "output_tokens": 200, '
            '"input_tokens_details": {"cached_tokens": 100}, '
            '"output_tokens_details": {"reasoning_tokens": 50}}}'
        )
        inp, out = llm._extract_usage_from_completed(raw)
        self.assertEqual(inp, 500)
        self.assertEqual(out, 200)


class HttpxClientCacheTests(unittest.TestCase):
    """Test _get_httpx_client caching and cleanup."""

    def setUp(self) -> None:
        llm._httpx_client = None

    def tearDown(self) -> None:
        if llm._httpx_client is not None:
            try:
                llm._httpx_client.close()
            except Exception:
                pass
        llm._httpx_client = None

    def test_client_is_cached(self) -> None:
        with mock.patch.dict(os.environ, {"SEMIA_AUDIT_LLM_TIMEOUT": "30"}, clear=False):
            c1 = llm._get_httpx_client()
            c2 = llm._get_httpx_client()
            self.assertIs(c1, c2)

    def test_client_recreated_after_clear(self) -> None:
        with mock.patch.dict(os.environ, {"SEMIA_AUDIT_LLM_TIMEOUT": "30"}, clear=False):
            c1 = llm._get_httpx_client()
            c1.close()
            llm._httpx_client = None
            c2 = llm._get_httpx_client()
            self.assertIsNot(c1, c2)


class PipelineCleanupTests(unittest.TestCase):
    """Test that _run_single cleans up httpx client."""

    def test_run_single_clears_httpx_client(self) -> None:
        from semia_audit import pipeline

        sentinel = mock.MagicMock()
        llm._httpx_client = sentinel

        def fake_stage2(skill_id, output_dir, *, verbose, force=False):
            pass

        with mock.patch("semia_audit.stage2_facts.run_stage2", side_effect=fake_stage2):
            import tempfile
            with tempfile.TemporaryDirectory() as tmpdir:
                pipeline._run_single(2, "test/skill", Path(tmpdir), False)

        self.assertIsNone(llm._httpx_client)
        sentinel.close.assert_called_once()


class ChatOpenaiResponsesEndToEndTests(unittest.TestCase):
    """End-to-end test for _chat_openai_responses with mocked httpx."""

    def setUp(self) -> None:
        llm._httpx_client = None

    def tearDown(self) -> None:
        if llm._httpx_client is not None:
            try:
                llm._httpx_client.close()
            except Exception:
                pass
        llm._httpx_client = None

    def test_streams_delta_events_and_extracts_usage(self) -> None:
        sse_body = (
            b'event: response.output_text.delta\n'
            b'data: {"delta": "Hello"}\n'
            b'\n'
            b'event: response.output_text.delta\n'
            b'data: {"delta": " world"}\n'
            b'\n'
            b'event: response.completed\n'
            b'data: {"usage": {"input_tokens": 100, "output_tokens": 50}}\n'
            b'\n'
        )

        mock_resp = mock.MagicMock()
        mock_resp.status_code = 200
        mock_resp.iter_bytes.return_value = iter([sse_body])
        mock_resp.raise_for_status = mock.MagicMock()
        mock_resp.__enter__ = mock.MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = mock.MagicMock(return_value=False)

        mock_client = mock.MagicMock()
        mock_client.stream.return_value = mock_resp

        env = {
            "SEMIA_AUDIT_OPENAI_MODEL": "gpt-test",
            "SEMIA_AUDIT_OPENAI_API_KEY": "test-key",
            "SEMIA_AUDIT_OPENAI_ENDPOINT": "https://test.example/v1",
            "SEMIA_AUDIT_LLM_TIMEOUT": "10",
            "SEMIA_AUDIT_LLM_MAX_RETRIES": "0",
            "SEMIA_AUDIT_LLM_PROVIDER": "openai-responses",
        }

        messages = [
            {"role": "system", "content": "You are helpful."},
            {"role": "user", "content": "Say hello."},
        ]

        with mock.patch.dict(os.environ, env, clear=False):
            with mock.patch.object(llm, "_get_httpx_client", return_value=mock_client):
                result = llm._chat_openai_responses(
                    messages, temperature=0.0, verbose=False
                )

        self.assertEqual(result, "Hello world")

    def test_retries_on_429(self) -> None:
        sse_body = (
            b'event: response.output_text.delta\n'
            b'data: {"delta": "ok"}\n'
            b'\n'
            b'event: response.completed\n'
            b'data: {"usage": {"input_tokens": 1, "output_tokens": 1}}\n'
            b'\n'
        )

        mock_resp_429 = mock.MagicMock()
        mock_resp_429.status_code = 429
        mock_resp_429.request = mock.MagicMock()
        mock_resp_429.__enter__ = mock.MagicMock(return_value=mock_resp_429)
        mock_resp_429.__exit__ = mock.MagicMock(return_value=False)

        mock_resp_ok = mock.MagicMock()
        mock_resp_ok.status_code = 200
        mock_resp_ok.iter_bytes.return_value = iter([sse_body])
        mock_resp_ok.raise_for_status = mock.MagicMock()
        mock_resp_ok.__enter__ = mock.MagicMock(return_value=mock_resp_ok)
        mock_resp_ok.__exit__ = mock.MagicMock(return_value=False)

        mock_client = mock.MagicMock()
        mock_client.stream.side_effect = [mock_resp_429, mock_resp_ok]

        env = {
            "SEMIA_AUDIT_OPENAI_MODEL": "gpt-test",
            "SEMIA_AUDIT_OPENAI_API_KEY": "test-key",
            "SEMIA_AUDIT_LLM_TIMEOUT": "10",
            "SEMIA_AUDIT_LLM_MAX_RETRIES": "1",
            "SEMIA_AUDIT_LLM_PROVIDER": "openai-responses",
        }

        messages = [
            {"role": "system", "content": "sys"},
            {"role": "user", "content": "usr"},
        ]

        with mock.patch.dict(os.environ, env, clear=False):
            with mock.patch.object(llm, "_get_httpx_client", return_value=mock_client):
                with mock.patch("time.sleep"):
                    result = llm._chat_openai_responses(
                        messages, temperature=0.0, verbose=False
                    )

        self.assertEqual(result, "ok")
        self.assertEqual(mock_client.stream.call_count, 2)


if __name__ == "__main__":
    unittest.main()
