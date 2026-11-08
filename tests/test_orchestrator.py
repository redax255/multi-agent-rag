"""Run a full debate with every agent's LLM call replaced by a canned reply."""
import autogen
import pytest

from core.debate_orchestrator import DebateOrchestrator


class FakeRetriever:
    def get_context(self, query):
        return f"RELEVANT INFORMATION: facts about {query}"


def fake_llm(agent_name):
    def reply(recipient, messages=None, sender=None, config=None):
        return True, f"{agent_name} answer"

    return reply


@pytest.fixture
def orchestrator():
    orch = DebateOrchestrator(FakeRetriever())
    orch.setup_group_chat()
    for wrapper in orch.agents.values():
        agent = wrapper.get_agent()
        agent.register_reply([autogen.Agent, None], fake_llm(agent.name), position=0)
    return orch


def test_agents_speak_in_debate_order(orchestrator):
    result = orchestrator.start_debate("Remote work policy")

    assert result["success"] is True
    speakers = [m.get("name") for m in result["messages"]]
    # The first message is the prompt sent by the Researcher to start the chat.
    assert speakers == ["Researcher", "Researcher", "Optimist", "Pessimist", "Moderator"]


def test_conclusion_is_the_moderator_message(orchestrator):
    result = orchestrator.start_debate("Remote work policy")

    assert result["conclusion"] == "Moderator answer"


def test_initial_prompt_contains_topic_context_and_rag_data(orchestrator):
    result = orchestrator.start_debate("Remote work policy", "Small team")

    prompt = result["messages"][0]["content"]
    assert "DEBATE TOPIC: Remote work policy" in prompt
    assert "CONTEXT: Small team" in prompt
    assert "facts about Remote work policy" in prompt


def test_errors_are_returned_not_raised(orchestrator):
    def broken(recipient, messages=None, sender=None, config=None):
        raise RuntimeError("LLM unavailable")

    orchestrator.agents["optimist"].get_agent().register_reply(
        [autogen.Agent, None], broken, position=0
    )

    result = orchestrator.start_debate("Remote work policy")

    assert result == {"success": False, "error": "LLM unavailable"}
