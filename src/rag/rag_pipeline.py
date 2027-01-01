
from src.rag.retriever import retrieve_documents
from src.rag.context_builder import build_context
from src.rag.rag_prompt_builder import build_rag_prompt


def run_rag_pipeline(question):
    """Run retrieval, context building and prompt generation."""

    retrieved_documents = retrieve_documents(
        query=question,
        top_k=3
    )

    context = build_context(retrieved_documents)

    prompt = build_rag_prompt(
        question=question,
        context=context
    )

    return {
        "question": question,
        "retrieved_documents": retrieved_documents,
        "context": context,
        "prompt": prompt
    }


if __name__ == "__main__":
    question = "How can residents report road damage?"

    result = run_rag_pipeline(question)

    print("\nCIVICLENS COMPLETE RAG PIPELINE")
    print("=" * 50)

    print("\nQUESTION:")
    print(result["question"])

    print("\nRETRIEVED DOCUMENTS:")
    for document in result["retrieved_documents"]:
        print(
            document["source"],
            "| Score:",
            document["score"]
        )

    print("\nGENERATED CONTEXT:")
    print(result["context"])

    print("\nFINAL AI PROMPT:")
    print(result["prompt"]["user_prompt"])
