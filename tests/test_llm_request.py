"""Check the HTTP request an agent sends to Groq, without any network access."""
import json

import openai._base_client as openai_base_client
import pytest

from agents.optimist import OptimistAgent
from config import Config

# openai is not pinned: recent versions use httpx2, older ones httpx.
http = getattr(openai_base_client, "httpx2", None) or openai_base_client.httpx

FAKE_COMPLETION = {
    "id": "chatcmpl-test",
    "object": "chat.completion",
    "created": 0,
    "model": "openai/gpt-oss-20b",
    "choices": [
        {
            "index": 0,
            "message": {"role": "assistant", "content": "Stubbed answer"},
            "finish_reason": "stop",
        }
    ],
    "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
}


@pytest.fixture
def captured_requests(monkeypatch, tmp_path):
    """Answer every HTTP call with a canned completion and record the request."""
    # AutoGen 0.2 caches LLM replies in ./.cache by default; use an empty folder
    # so a reply from an earlier run is not replayed instead of a real request.
    monkeypatch.chdir(tmp_path)
    requests = []

    def fake_send(self, request, **kwargs):
        requests.append(request)
        return http.Response(200, json=FAKE_COMPLETION, request=request)

    monkeypatch.setattr(http.Client, "send", fake_send)
    return requests


def test_agent_calls_groq_with_configured_model(captured_requests):
    agent = OptimistAgent().get_agent()

    reply = agent.generate_reply(messages=[{"role": "user", "content": "Hello"}])

    assert reply == "Stubbed answer"
    assert len(captured_requests) == 1
    request = captured_requests[0]
    assert str(request.url) == "https://api.groq.com/openai/v1/chat/completions"

    body = json.loads(request.content)
    assert body["model"] == Config.MODEL_NAME == "openai/gpt-oss-20b"
    assert body["reasoning_effort"] == Config.REASONING_EFFORT == "low"
    assert body["max_tokens"] == Config.MAX_TOKENS
    assert body["messages"][0]["role"] == "system"
