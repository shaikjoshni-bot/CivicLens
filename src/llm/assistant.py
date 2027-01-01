import requests

from src.llm.prompt_builder import build_prompt
from src.llm.llm_client import generate_response


def answer_question(user_question, database_results):
    """
    Build a prompt using verified database results
    and request an explanation from the LLM.
    """

    prompt = build_prompt(user_question, database_results)

    try:
        answer = generate_response(
            prompt["system_prompt"],
            prompt["user_prompt"]
        )
        return answer

    except (ValueError, requests.RequestException, KeyError, TypeError):
        return (
            "CivicLens AI is currently unavailable. "
            "Please try again later."
        )