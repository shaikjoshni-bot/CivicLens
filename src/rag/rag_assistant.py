
from src.rag.rag_pipeline import run_rag_pipeline
from src.llm.llm_client import generate_response


def answer_question(question):
    pipeline_result = run_rag_pipeline(question)

    prompt = pipeline_result["prompt"]

    answer = generate_response(
        prompt["system_prompt"],
        prompt["user_prompt"]
    )

    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("LLM returned an empty or invalid response.")

    sources = [
        {
            "source": document["source"],
            "chunk_id": document["chunk_id"]
        }
        for document in pipeline_result["retrieved_documents"]
    ]

    return {
        "question": question,
        "answer": answer.strip(),
        "sources": sources
    }


if __name__ == "__main__":
    print("CivicLens RAG Assistant")
    print("Import answer_question() to use the assistant.")
