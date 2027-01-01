
from unittest.mock import patch

from src.llm.sql_workflow import (
    prepare_sql_preview,
    execute_approved_sql
)


@patch("src.llm.sql_workflow.generate_sql_draft")
def test_sql_preview(mock_generate):
    mock_generate.return_value = (
        "SELECT complaint_type FROM service_requests LIMIT 5"
    )

    result = prepare_sql_preview(
        "Show complaint types",
        {},
        ["top_complaints"]
    )

    assert result["success"] is True
    assert result["sql"] is not None


def test_execution_without_approval():
    sql = "SELECT complaint_type FROM service_requests LIMIT 5"

    result = execute_approved_sql(sql, user_approved=False)

    assert result["success"] is False
    assert result["results"] == []


def test_execution_with_approval():
    sql = "SELECT complaint_type FROM service_requests LIMIT 5"

    result = execute_approved_sql(sql, user_approved=True)

    assert result["success"] is True
