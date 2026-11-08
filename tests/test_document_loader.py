import pytest

from rag.document_loader import DocumentLoader


@pytest.fixture
def loader(tmp_path, monkeypatch):
    # DocumentLoader creates data/documents in the current folder.
    monkeypatch.chdir(tmp_path)
    return DocumentLoader()


def test_loads_txt_and_md_files(loader, tmp_path):
    txt = tmp_path / "notes.txt"
    txt.write_text("  Plain text content.  \n", encoding="utf-8")
    md = tmp_path / "readme.md"
    md.write_text("# Title\nMarkdown content.", encoding="utf-8")

    docs = loader.load_documents([str(txt), str(md)])

    assert [d["filename"] for d in docs] == ["notes.txt", "readme.md"]
    assert docs[0]["content"] == "Plain text content."
    assert docs[1]["content"].startswith("# Title")
    assert docs[0]["source"] == str(txt)


def test_skips_missing_and_unsupported_files(loader, tmp_path):
    other = tmp_path / "table.csv"
    other.write_text("a,b\n1,2", encoding="utf-8")

    docs = loader.load_documents([str(tmp_path / "missing.txt"), str(other)])

    assert docs == []


def test_creates_documents_folder(loader, tmp_path):
    assert (tmp_path / "data" / "documents").is_dir()
