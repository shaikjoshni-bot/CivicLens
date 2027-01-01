
import pytest
from unittest.mock import patch

from src.llm.insight_generator import generate_insights


@patch("src.llm.insight_generator.generate_response")
def test_generate_insights(mock_generate):
    mock_generate.return_value = (
        "Illegal Parking is the top complaint in this sample."
    )

    report = {
        "basic_metrics": {"total_requests": 10000},
        "top_complaints": [
            {
                "complaint_type": "Illegal Parking",
                "request_count": 1431
            }
        ],
        "monthly_trends": [
            {
                "month": "2026-12",
                "request_count": 10000
            }
        ]
    }

    result = generate_insights(report)

    assert "top complaint" in result.lower()
    mock_generate.assert_called_once()


@patch("src.llm.insight_generator.generate_response")
def test_empty_response_raises_error(mock_generate):
    mock_generate.return_value = " "

    report = {
        "basic_metrics": {"total_requests": 10000}
    }

    with pytest.raises(ValueError):
        generate_insights(report)
