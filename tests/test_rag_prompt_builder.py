
import pytest

from src.rag.rag_prompt_builder import build_rag_prompt


def test_build_rag_prompt():
    prompt = build_rag_prompt(
        "How can I report road damage?",
        "Residents can report damaged roads."
    )

    assert "CivicLens" in prompt["system_prompt"]
    assert "road damage" in prompt["user_prompt"]
    assert "damaged roads" in prompt["user_prompt"]


def test_prompt_contains_safety_rules():
    prompt = build_rag_prompt(
        "How can I report road damage?",
        "Residents can report damaged roads."
    )

    assert "Do not invent" in prompt["system_prompt"]
    assert "supplied knowledge-base context" in prompt["system_prompt"]


def test_empty_question():
    with pytest.raises(ValueError):
        build_rag_prompt("", "Some context")


def test_empty_context():
    with pytest.raises(ValueError):
        build_rag_prompt("Some question", "")


def test_whitespace_question():
    with pytest.raises(ValueError):
        build_rag_prompt("   ", "Some context")
