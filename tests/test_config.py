import pytest

from config import Config


def test_validate_config_fails_without_key(monkeypatch):
    monkeypatch.setattr(Config, "GROQ_API_KEY", "")
    with pytest.raises(ValueError, match="GROQ_API_KEY"):
        Config.validate_config()


def test_validate_config_passes_with_key():
    assert Config.validate_config() is True


def test_chunk_overlap_is_smaller_than_chunk_size():
    assert 0 <= Config.CHUNK_OVERLAP < Config.CHUNK_SIZE
