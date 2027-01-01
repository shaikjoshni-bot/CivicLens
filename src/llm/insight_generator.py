
import json
from pathlib import Path

from src.llm.insight_prompt_builder import build_insight_prompt
from src.llm.insight_validator import validate_insight_numbers
from src.llm.llm_client import generate_response


REPORT_PATH = Path("reports/analytics_report.json")


def load_analytics_report(report_path=REPORT_PATH):
    with open(report_path, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_insights(analytics_report):
    prompt = build_insight_prompt(analytics_report)

    response = generate_response(
        prompt["system_prompt"],
        prompt["user_prompt"]
    )

    if not isinstance(response, str) or not response.strip():
        raise ValueError("The LLM returned an empty or invalid response.")

    return response.strip()


def generate_validated_insights(analytics_report):
    insight = generate_insights(analytics_report)

    validation = validate_insight_numbers(
        insight,
        analytics_report
    )

    return {
        "insight": insight,
        "validation": validation
    }


def main():
    report = load_analytics_report()
    result = generate_validated_insights(report)

    print("\nCIVICLENS GENAI INSIGHTS")
    print("=" * 50)

    print(result["insight"])

    print("\nVALIDATION RESULT")
    print("=" * 50)
    print(result["validation"]["message"])

    if result["validation"]["unsupported_numbers"]:
        print(
            "Unsupported numbers:",
            result["validation"]["unsupported_numbers"]
        )


if __name__ == "__main__":
    main()
