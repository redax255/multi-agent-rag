"""Shared test setup: no API key, no network, no model download."""
import os
import socket
import zlib

import numpy as np
import pytest

# Must be set before chromadb or huggingface code is imported.
os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["GROQ_API_KEY"] = "test-key-not-real"

from config import Config  # noqa: E402


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Fail any test that tries to open a network connection."""

    def guard(*args, **kwargs):
        raise RuntimeError("Network access is disabled in tests")

    monkeypatch.setattr(socket.socket, "connect", guard)
    monkeypatch.setattr(socket, "create_connection", guard)


@pytest.fixture(autouse=True)
def fake_api_key(monkeypatch):
    monkeypatch.setattr(Config, "GROQ_API_KEY", "test-key-not-real")


class FakeEmbeddingModel:
    """Stand-in for SentenceTransformer: hashed bag of words, no download."""

    DIM = 128

    def __init__(self, *args, **kwargs):
        pass

    def encode(self, texts):
        vectors = np.zeros((len(texts), self.DIM), dtype=np.float32)
        for row, text in enumerate(texts):
            for word in text.lower().split():
                word = word.strip(".,;:!?")
                if word:
                    vectors[row, zlib.crc32(word.encode()) % self.DIM] += 1.0
        return vectors
