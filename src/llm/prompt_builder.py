from pathlib import Path
import json


def load_system_prompt():
    """Load CivicLens system instructions."""

    prompt_path = Path("prompts/system_prompt.txt")

    return prompt_path.read_text(encoding="utf-8")


def build_prompt(user_question, database_results):
    """Combine the question and verified database results."""

    system_prompt = load_system_prompt()

    context = json.dumps(database_results, indent=4, default=str)

    user_prompt = f"""
User Question:
{user_question}

Verified Database Results:
{context}

Answer the question using only the database results.
If the results do not contain enough information,
clearly explain that.
"""

    return {
        "system_prompt": system_prompt,
        "user_prompt": user_prompt
    }


if __name__ == "__main__":

    sample_results = {
        "top_complaint": "Noise - Residential",
        "total_requests": 2500
    }

    question = "Which complaint is most common?"

    prompt = build_prompt(question, sample_results)

    print("========== SYSTEM PROMPT ==========")
    print(prompt["system_prompt"])

    print("\n========== USER PROMPT ==========")
    print(prompt["user_prompt"])