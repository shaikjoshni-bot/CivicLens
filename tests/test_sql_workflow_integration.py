
from unittest.mock import patch

from src.llm.sql_workflow import (
    prepare_sql_preview,
    execute_approved_sql
)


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


@patch("src.llm.sql_workflow.generate_sql_draft")
def test_sql_preview_workflow(mock_generate):

    mock_generate.return_value = (
        "SELECT complaint_type "
        "FROM service_requests LIMIT 5"
    )

    result = prepare_sql_preview(
        "Show top complaint types",
        SCHEMA,
        ALLOWED_QUESTIONS
    )

    assert result["success"] is True
    assert result["sql"] is not None


def test_execution_without_approval():

    sql = "SELECT complaint_type FROM service_requests LIMIT 5"

    result = execute_approved_sql(
        sql,
        user_approved=False
    )

    assert result["success"] is False


def test_execution_with_approval():

    sql = "SELECT complaint_type FROM service_requests LIMIT 5"

    result = execute_approved_sql(
        sql,
        user_approved=True
    )

    assert result["success"] is True
    assert len(result["results"]) <= 5
