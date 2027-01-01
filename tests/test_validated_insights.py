
from unittest.mock import patch

from src.llm.insight_generator import generate_validated_insights


@patch("src.llm.insight_generator.generate_response")
def test_validated_insight(mock_generate):
    mock_generate.return_value = (
        "There were 10000 requests. "
        "Illegal Parking received 1431 requests."
    )

    report = {
        "basic_metrics": {
            "total_requests": 10000
        },
        "top_complaints": [
            {
                "complaint_type": "Illegal Parking",
                "request_count": 1431
            }
        ]
    }

    result = generate_validated_insights(report)

    assert result["validation"]["valid"] is True
    assert result["validation"]["unsupported_numbers"] == []


@patch("src.llm.insight_generator.generate_response")
def test_invalidated_insight(mock_generate):
    mock_generate.return_value = "There were 9999 requests."

    report = {
        "basic_metrics": {
            "total_requests": 10000
        }
    }

    result = generate_validated_insights(report)

    assert result["validation"]["valid"] is False
    assert 9999.0 in result["validation"]["unsupported_numbers"]
