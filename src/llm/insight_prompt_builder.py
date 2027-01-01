
import json


def build_insight_prompt(analytics_report):

    system_prompt = """
You are CivicLens, a data analytics insight assistant.

Your task is to explain verified NYC 311 service request
analytics in simple language.

Rules:
1. Use only the statistics provided in the report.
2. Never invent numbers or statistics.
3. Explain important patterns clearly.
4. Identify the highest and lowest categories when useful.
5. Clearly distinguish observations from hypotheses.
6. Mention data limitations.
7. Do not claim that correlation proves causation.
8. If the data is insufficient, say so.
9. Keep the explanation concise and professional.
"""

    user_prompt = f"""
Analyze the following CivicLens analytics report.

ANALYTICS REPORT:
{json.dumps(analytics_report, indent=4)}

Please provide:

1. Overall summary.
2. Top complaint observations.
3. Borough-wise observations.
4. Monthly trend observations.
5. Request status observations.
6. Data limitations.
7. Three possible insights for further investigation.

Important:
The monthly data contains only one month.
Do not claim that requests increased or decreased over time.
All conclusions must be supported by the supplied data.
"""

    return {
        "system_prompt": system_prompt.strip(),
        "user_prompt": user_prompt.strip()
    }
