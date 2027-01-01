
from src.llm.sql_assistant import generate_sql_draft
from src.database.sql_query_runner import run_sql_query


def prepare_sql_preview(user_question, schema_context, allowed_questions):
    try:
        sql_draft = generate_sql_draft(
            user_question,
            schema_context,
            allowed_questions
        )

        if sql_draft == "UNSUPPORTED_QUESTION":
            return {
                "success": False,
                "message": "This question is not supported.",
                "sql": None
            }

        return {
            "success": True,
            "message": "SQL draft generated. Review before execution.",
            "sql": sql_draft
        }

    except Exception as error:
        return {
            "success": False,
            "message": str(error),
            "sql": None
        }


def execute_approved_sql(sql_draft, user_approved=False):
    if not user_approved:
        return {
            "success": False,
            "message": "Execution cancelled. Human approval is required.",
            "sql": sql_draft,
            "results": []
        }

    return run_sql_query(sql_draft)
