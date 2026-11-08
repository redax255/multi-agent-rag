"""Run one debate with the RAG pipeline on a small sample document.

Manual script: it calls the Groq API, so GROQ_API_KEY must be set.
The first run downloads the all-MiniLM-L6-v2 embedding model.
Usage: python scripts/run_debate_with_rag.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import Config
from core.debate_orchestrator import DebateOrchestrator
from rag.document_loader import DocumentLoader
from rag.retriever import RAGRetriever
from rag.vector_store import VectorStore

# Fictional sample document. Every company name and figure below is made up.
SAMPLE_DOCUMENT = """
ACME LOGISTICS - INTERNAL NOTE (FICTIONAL EXAMPLE)

PROJECT: Replace the paper delivery log with a mobile app for drivers.

CURRENT SITUATION:
- 40 drivers fill in paper forms that are typed in again at the office.
- Office staff spend about two hours per day on data entry.
- Errors in addresses and signatures are found every week.

PROPOSAL:
- A simple mobile app to record deliveries, photos and signatures.
- Data synced to a central database every evening.
- Estimated budget: 30,000 EUR for the first version.

CONCERNS:
- Some drivers are not used to smartphones.
- Network coverage is poor in rural areas.
- The IT team has no mobile development experience.

EXPECTED BENEFITS:
- Less manual data entry at the office.
- Faster detection of failed deliveries.
- Better tracking for customer complaints.
"""


def main():
    print("Multi-agent debate with RAG")
    print("=" * 40)

    try:
        Config.validate_config()
    except ValueError as e:
        print(f"Config error: {e}")
        return

    data_dir = Path("data/documents")
    data_dir.mkdir(parents=True, exist_ok=True)
    doc_path = data_dir / "sample_fictional_note.txt"
    doc_path.write_text(SAMPLE_DOCUMENT, encoding="utf-8")

    documents = DocumentLoader().load_documents([str(doc_path)])
    vector_store = VectorStore()
    vector_store.add_documents(documents)
    retriever = RAGRetriever(vector_store)
    print("RAG pipeline ready (1 sample document indexed)")

    orchestrator = DebateOrchestrator(retriever)
    topic = "Should ACME Logistics build the mobile delivery app?"
    context = "Weigh the cost and the risks against the expected benefits"

    print(f"\nTopic: {topic}")
    print("Starting debate...")
    result = orchestrator.start_debate(topic, context)

    if not result["success"]:
        print(f"Debate failed: {result['error']}")
        return

    print(f"Messages exchanged: {len(result['messages'])}")
    for i, msg in enumerate(result["messages"], 1):
        speaker = msg.get("name", "Unknown")
        content = msg.get("content", "")[:250]
        print(f"\n{i}. {speaker}:\n   {content}...")

    if result["conclusion"]:
        print("\nModerator conclusion:")
        print(result["conclusion"][:500] + "...")


if __name__ == "__main__":
    main()
