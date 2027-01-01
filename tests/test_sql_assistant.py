
from unittest.mock import patch

import pytest

from src.llm.sql_assistant import generate_sql_draft


SCHEMA = {
    "service_requests": [
        "complaint_type",
        "borough",
        "status",
        "created_date"
    ]
}

ALLOWED_QUESTIONS = [
    "total_requests",
    "top_complaints",
    "borough_distribution"
]


@patch("src.llm.sql_assistant.generate_response")
def test_generate_sql_draft(mock_response):
    mock_response.return_value = (
        "SELECT complaint_type "
        "FROM service_requests LIMIT 10"
    )

    result = generate_sql_draft(
        "Show top complaint types",
        SCHEMA,
        ALLOWED_QUESTIONS
    )

    assert "SELECT" in result
    assert "service_requests" in result
    mock_response.assert_called_once()


@patch("src.llm.sql_assistant.generate_response")
def test_unsupported_question(mock_response):
    mock_response.return_value = "UNSUPPORTED_QUESTION"

    result = generate_sql_draft(
        "Tell me something unrelated",
        SCHEMA,
        ALLOWED_QUESTIONS
    )

    assert result == "UNSUPPORTED_QUESTION"


@patch("src.llm.sql_assistant.generate_response")
def test_empty_response(mock_response):
    mock_response.return_value = ""

    with pytest.raises(ValueError):
        generate_sql_draft(
            "Show top complaint types",
            SCHEMA,
            ALLOWED_QUESTIONS
        )
