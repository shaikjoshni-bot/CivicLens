
def build_context(retrieved_documents):
    """Combine retrieved documents into a structured context."""

    if not retrieved_documents:
        return "No relevant information was found in the knowledge base."

    context_parts = []

    for index, document in enumerate(retrieved_documents, start=1):
        source = document["source"]
        content = document["content"]

        context_parts.append(
            f"Source {index}: {source}\n"
            f"Content:\n{content}"
        )

    return "\n\n".join(context_parts)


if __name__ == "__main__":
    sample_documents = [
        {
            "source": "civic_services.txt",
            "content": (
                "Residents can report damaged roads and potholes."
            )
        }
    ]

    context = build_context(sample_documents)

    print("\nCIVICLENS RAG CONTEXT")
    print("=" * 40)
    print(context)
