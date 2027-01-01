
import json


def build_sql_prompt(user_question, schema_context, allowed_questions):
    """
    Build a safe prompt for generating SQL drafts.
    The generated SQL must be validated before execution.
    """

    if not user_question or not user_question.strip():
        raise ValueError("User question cannot be empty.")

    return {
        "system_prompt": """
You are CivicLens, a SQL query assistant.

Your task is to convert approved analytical questions
into SQLite SELECT query drafts.

Rules:
1. Use only the approved tables and columns.
2. Generate only SELECT queries.
3. Never generate INSERT, UPDATE, DELETE, DROP,
   ALTER, CREATE or other modification commands.
4. Never generate multiple SQL statements.
5. Every query must include LIMIT 1000 or less.
6. Do not invent table names or column names.
7. Do not execute SQL.
8. Return only the SQL query without Markdown.
9. If the question is not supported, return:
   UNSUPPORTED_QUESTION
""",

        "user_prompt": f"""
USER QUESTION:
{user_question}

APPROVED DATABASE SCHEMA:
{json.dumps(schema_context, indent=2)}

ALLOWED ANALYTICAL QUESTIONS:
{json.dumps(allowed_questions, indent=2)}

Generate one SQLite SELECT query draft.
"""
    }


if __name__ == "__main__":
    sample_schema = {
        "service_requests": [
            "complaint_type",
            "borough",
            "status",
            "created_date"
        ]
    }

    sample_questions = [
        "total_requests",
        "top_complaints",
        "borough_distribution"
    ]

    result = build_sql_prompt(
        "Show the top complaint types",
        sample_schema,
        sample_questions
    )

    print("SYSTEM PROMPT:")
    print(result["system_prompt"])

    print("\nUSER PROMPT:")
    print(result["user_prompt"])
