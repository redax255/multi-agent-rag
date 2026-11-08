"""Run one debate from the command line, without documents.

Manual script: it calls the Groq API, so GROQ_API_KEY must be set.
Usage: python scripts/run_debate.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import Config
from core.debate_orchestrator import DebateOrchestrator


def main():
    print("Multi-agent debate (no documents)")
    print("=" * 40)

    try:
        Config.validate_config()
    except ValueError as e:
        print(f"Config error: {e}")
        return

    orchestrator = DebateOrchestrator()
    topic = "Should a small company move its internal tools to the cloud?"

    print(f"\nTopic: {topic}")
    print("Starting debate...")

    result = orchestrator.start_debate(topic, "Consider cost, security and team skills")

    if not result["success"]:
        print(f"Debate failed: {result['error']}")
        return

    print(f"Messages exchanged: {len(result['messages'])}")
    print("\nDebate summary:")
    for i, msg in enumerate(result["messages"], 1):
        speaker = msg.get("name", "Unknown")
        content = msg.get("content", "")[:150]
        print(f"{i}. {speaker}: {content}...")

    if result["conclusion"]:
        print("\nModerator conclusion:")
        print(result["conclusion"][:300] + "...")


if __name__ == "__main__":
    main()
