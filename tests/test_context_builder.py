
from src.rag.context_builder import build_context


def test_build_context():
    documents = [
        {
            "source": "civic_services.txt",
            "content": "Residents can report road damage."
        }
    ]

    context = build_context(documents)

    assert "civic_services.txt" in context
    assert "road damage" in context


def test_build_context_multiple_documents():
    documents = [
        {
            "source": "roads.txt",
            "content": "Report damaged roads."
        },
        {
            "source": "water.txt",
            "content": "Report water supply problems."
        }
    ]

    context = build_context(documents)

    assert "damaged roads" in context
    assert "water supply" in context


def test_empty_documents():
    context = build_context([])

    assert "No relevant information" in context
