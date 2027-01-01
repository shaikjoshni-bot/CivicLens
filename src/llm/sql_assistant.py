
from src.llm.sql_prompt_builder import build_sql_prompt
from src.llm.llm_client import generate_response


def generate_sql_draft(
    user_question,
    schema_context,
    allowed_questions
):
    """
    Generate an SQL draft using the configured LLM client.
    This function does not execute SQL.
    """

    prompt = build_sql_prompt(
        user_question,
        schema_context,
        allowed_questions
    )

    response = generate_response(
        prompt["system_prompt"],
        prompt["user_prompt"]
    )

    if not isinstance(response, str):
        raise ValueError("Invalid LLM response.")

    sql_draft = response.strip()

    if sql_draft == "UNSUPPORTED_QUESTION":
        return sql_draft

    if not sql_draft:
        raise ValueError("The LLM returned an empty SQL draft.")

    return sql_draft
