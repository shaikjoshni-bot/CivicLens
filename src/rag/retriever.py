
import re

from src.rag.document_processor import process_documents


def tokenize(text):
    """Convert text into lowercase searchable words."""
    return set(re.findall(r"\b[a-zA-Z]{2,}\b", text.lower()))


def retrieve_documents(query, chunks=None, top_k=3):
    """Retrieve the most relevant chunks using keyword overlap."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    if chunks is None:
        chunks = process_documents()

    query_words = tokenize(query)

    results = []

    for chunk in chunks:
        chunk_words = tokenize(chunk["content"])
        matched_words = query_words.intersection(chunk_words)

        score = len(matched_words)

        if score > 0:
            results.append({
                "chunk_id": chunk["chunk_id"],
                "source": chunk["source"],
                "content": chunk["content"],
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":
    question = "How can residents report road damage?"

    results = retrieve_documents(question)

    print("\nCIVICLENS RETRIEVAL ENGINE")
    print("=" * 45)
    print("Question:", question)

    for result in results:
        print("\nSource:", result["source"])
        print("Chunk:", result["chunk_id"])
        print("Score:", result["score"])
        print("Content:", result["content"])
