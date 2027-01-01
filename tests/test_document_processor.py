
from unittest.mock import patch

from src.rag.document_processor import process_documents


@patch("src.rag.document_processor.load_documents")
def test_process_documents(mock_load):
    mock_load.return_value = [
        {
            "source": "test.txt",
            "content": "A" * 1200
        }
    ]

    chunks = process_documents(chunk_size=500, overlap=100)

    assert len(chunks) == 3
    assert chunks[0]["source"] == "test.txt"
    assert chunks[0]["chunk_id"] == "test.txt_1"


@patch("src.rag.document_processor.load_documents")
def test_empty_documents(mock_load):
    mock_load.return_value = []

    chunks = process_documents()

    assert chunks == []
