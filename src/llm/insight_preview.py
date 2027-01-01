
import json
from pathlib import Path

from src.llm.insight_prompt_builder import build_insight_prompt


REPORT_PATH = Path("reports/analytics_report.json")


def load_report():
    with open(REPORT_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def preview_insight_prompt():
    report = load_report()
    prompt = build_insight_prompt(report)

    print("\nCIVICLENS OFFLINE INSIGHT PREVIEW")
    print("=" * 50)

    print("\nSYSTEM PROMPT")
    print("-" * 50)
    print(prompt["system_prompt"])

    print("\nUSER PROMPT")
    print("-" * 50)
    print(prompt["user_prompt"])

    return prompt


if __name__ == "__main__":
    preview_insight_prompt()
