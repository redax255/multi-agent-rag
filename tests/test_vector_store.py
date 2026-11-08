import pytest

import rag.vector_store as vector_store_module
from config import Config
from conftest import FakeEmbeddingModel
from rag.vector_store import VectorStore

SOLAR = "Solar panels convert sunlight into electricity for homes and offices. " * 40
CATS = "Cats are small domestic animals that sleep most of the day. " * 40


@pytest.fixture
def store(tmp_path, monkeypatch):
    monkeypatch.setattr(Config, "VECTOR_STORE_PATH", str(tmp_path / "chroma_db"))
    monkeypatch.setattr(vector_store_module, "SentenceTransformer", FakeEmbeddingModel)
    return VectorStore()


def test_splits_documents_into_chunks_of_configured_size(store):
    chunks = store.text_splitter.split_text(SOLAR)

    assert len(chunks) > 1
    assert all(len(chunk) <= Config.CHUNK_SIZE for chunk in chunks)


def test_add_documents_indexes_every_chunk(store):
    expected = len(store.text_splitter.split_text(SOLAR))

    store.add_documents([{"content": SOLAR, "source": "solar.txt", "filename": "solar.txt"}])

    assert store.get_collection_info()["document_count"] == expected


def test_skips_chunks_shorter_than_50_characters(store):
    store.add_documents([{"content": "Too short.", "source": "tiny.txt", "filename": "tiny.txt"}])

    assert store.get_collection_info()["document_count"] == 0


def test_search_returns_the_most_similar_document_first(store):
    store.add_documents([
        {"content": SOLAR, "source": "solar.txt", "filename": "solar.txt"},
        {"content": CATS, "source": "cats.txt", "filename": "cats.txt"},
    ])

    total = store.get_collection_info()["document_count"]
    results = store.search("how do solar panels produce electricity", n_results=total)

    filenames = [m["filename"] for m in results["metadatas"]]
    # Every solar chunk ranks before every cat chunk.
    assert filenames == sorted(filenames, key=lambda name: name != "solar.txt")
    assert filenames[0] == "solar.txt" and filenames[-1] == "cats.txt"
