
from unittest.mock import patch
import pytest

from src.rag.rag_assistant import answer_question


@patch("src.rag.rag_assistant.generate_response")
@patch("src.rag.rag_assistant.run_rag_pipeline")
def test_answer_question(mock_pipeline, mock_llm):

    mock_pipeline.return_value = {
        "prompt": {
            "system_prompt": "You are CivicLens.",
            "user_prompt": "How can I report road damage?"
        },
        "retrieved_documents": [
            {
                "source": "civic_services.txt",
                "chunk_id": "civic_services.txt_1"
            }
        ]
    }

    mock_llm.return_value = (
        "Residents can report road damage through "
        "official municipal complaint channels."
    )

    result = answer_question("How can I report road damage?")

    assert result["question"] == "How can I report road damage?"
    assert "road damage" in result["answer"]
    assert len(result["sources"]) == 1


@patch("src.rag.rag_assistant.generate_response")
@patch("src.rag.rag_assistant.run_rag_pipeline")
def test_empty_llm_response(mock_pipeline, mock_llm):

    mock_pipeline.return_value = {
        "prompt": {
            "system_prompt": "System",
            "user_prompt": "Question"
        },
        "retrieved_documents": []
    }

    mock_llm.return_value = ""

    with pytest.raises(ValueError):
        answer_question("How can I report road damage?")
