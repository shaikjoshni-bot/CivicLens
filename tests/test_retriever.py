
import pytest

from src.rag.retriever import retrieve_documents


SAMPLE_CHUNKS = [
    {
        "chunk_id": "doc_1",
        "source": "roads.txt",
        "content": "Residents can report road damage and potholes."
    },
    {
        "chunk_id": "doc_2",
        "source": "water.txt",
        "content": "Residents can report water supply problems."
    },
    {
        "chunk_id": "doc_3",
        "source": "noise.txt",
        "content": "Noise complaints can be reported by residents."
    }
]


def test_retrieve_relevant_document():
    results = retrieve_documents(
        "road damage",
        chunks=SAMPLE_CHUNKS
    )

    assert len(results) > 0
    assert results[0]["chunk_id"] == "doc_1"


def test_retriever_respects_top_k():
    results = retrieve_documents(
        "residents report",
        chunks=SAMPLE_CHUNKS,
        top_k=2
    )

    assert len(results) <= 2


def test_empty_query():
    with pytest.raises(ValueError):
        retrieve_documents("", chunks=SAMPLE_CHUNKS)


def test_invalid_top_k():
    with pytest.raises(ValueError):
        retrieve_documents("road damage", chunks=SAMPLE_CHUNKS, top_k=0)


def test_no_matching_documents():
    results = retrieve_documents(
        "airplane technology",
        chunks=SAMPLE_CHUNKS
    )

    assert results == []
