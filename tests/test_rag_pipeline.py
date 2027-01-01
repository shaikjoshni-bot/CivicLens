
from src.rag.rag_pipeline import run_rag_pipeline


def test_rag_pipeline():
    result = run_rag_pipeline(
        "How can residents report road damage?"
    )

    assert result["question"]
    assert len(result["retrieved_documents"]) > 0
    assert result["context"]
    assert "road damage" in result["prompt"]["user_prompt"].lower()


def test_rag_pipeline_contains_source():
    result = run_rag_pipeline(
        "How can residents report road damage?"
    )

    assert any(
        document["source"] == "civic_services.txt"
        for document in result["retrieved_documents"]
    )


def test_rag_pipeline_rejects_empty_question():
    import pytest

    with pytest.raises(ValueError):
        run_rag_pipeline("")
