
import pytest

from src.rag.text_chunker import chunk_text


def test_chunk_text_returns_chunks():
    text = "A" * 1200

    chunks = chunk_text(text, chunk_size=500, overlap=100)

    assert len(chunks) == 3
    assert len(chunks[0]) == 500
    assert len(chunks[1]) == 500
    assert len(chunks[2]) == 400


def test_empty_text_returns_empty_list():
    assert chunk_text("") == []


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=100, overlap=100)
