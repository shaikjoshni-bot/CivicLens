
from src.llm.insight_prompt_builder import build_insight_prompt


def test_prompt_contains_analytics():

    report = {
        "basic_metrics": {
            "total_requests": 10000
        },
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

    prompt = build_insight_prompt(report)

    assert "10000" in prompt["user_prompt"]
    assert "Illegal Parking" in prompt["user_prompt"]
    assert "2026-12" in prompt["user_prompt"]


def test_prompt_has_data_safety_rules():

    report = {"basic_metrics": {"total_requests": 10000}}

    prompt = build_insight_prompt(report)

    assert "Never invent numbers" in prompt["system_prompt"]
    assert "data limitations" in prompt["system_prompt"].lower()
