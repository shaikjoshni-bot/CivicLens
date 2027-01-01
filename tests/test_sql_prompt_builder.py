
import pytest

from src.llm.sql_prompt_builder import build_sql_prompt


def test_build_sql_prompt():
    schema = {
        "service_requests": [
            "complaint_type",
            "borough",
            "status"
        ]
    }

    questions = ["total_requests", "top_complaints"]

    result = build_sql_prompt(
        "Show top complaint types",
        schema,
        questions
    )

    assert "system_prompt" in result
    assert "user_prompt" in result
    assert "SELECT" in result["system_prompt"]
    assert "Show top complaint types" in result["user_prompt"]
    assert "service_requests" in result["user_prompt"]


def test_empty_question():
    with pytest.raises(ValueError):
        build_sql_prompt("", {}, [])