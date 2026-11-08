from rag.retriever import RAGRetriever


class FakeVectorStore:
    def __init__(self, documents, distances):
        self.documents = documents
        self.distances = distances

    def search(self, query, n_results=5):
        return {
            "documents": self.documents[:n_results],
            "metadatas": [{"filename": f"doc{i}.txt"} for i in range(len(self.documents))][:n_results],
            "distances": self.distances[:n_results],
        }


def test_drops_results_above_distance_threshold():
    store = FakeVectorStore(["close", "far", "medium"], [0.1, 0.9, 0.5])

    result = RAGRetriever(store).retrieve("query")

    assert result["documents"] == ["close", "medium"]
    assert result["sources"] == ["doc0.txt", "doc2.txt"]
    assert [round(s, 2) for s in result["relevance_scores"]] == [0.9, 0.5]


def test_truncates_long_documents_to_500_chars():
    store = FakeVectorStore(["x" * 2000], [0.2])

    result = RAGRetriever(store).retrieve("query")

    assert len(result["documents"][0]) == 500


def test_context_when_nothing_is_relevant():
    store = FakeVectorStore(["far"], [0.95])

    assert RAGRetriever(store).get_context("query") == "No relevant documents found."


def test_context_lists_sources_and_respects_max_length():
    store = FakeVectorStore(["a" * 400, "b" * 400, "c" * 400], [0.1, 0.2, 0.3])

    context = RAGRetriever(store).get_context("query", max_length=1000)

    assert context.startswith("RELEVANT INFORMATION:")
    assert "Source 1 (doc0.txt)" in context
    assert "Source 2 (doc1.txt)" in context
    assert "Source 3" not in context
    assert len(context) <= 1000
