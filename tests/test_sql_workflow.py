
from unittest.mock import patch

from src.llm.sql_assistant import generate_sql_draft
from src.database.sql_validator import validate_sql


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
def test_valid_sql_workflow(mock_response):
    mock_response.return_value = (
        "SELECT complaint_type "
        "FROM service_requests LIMIT 10"
    )

    sql = generate_sql_draft(
        "Show top complaint types",
        SCHEMA,
        ALLOWED_QUESTIONS
    )

    valid, message = validate_sql(sql)

    assert valid is True
    print("SQL:", sql)
    print("Validation:", message)


@patch("src.llm.sql_assistant.generate_response")
def test_unsafe_sql_workflow(mock_response):
    mock_response.return_value = (
        "DELETE FROM service_requests"
    )

    sql = generate_sql_draft(
        "Delete all requests",
        SCHEMA,
        ALLOWED_QUESTIONS
    )

    valid, message = validate_sql(sql)

    assert valid is False
    print("Unsafe SQL blocked:", message)
