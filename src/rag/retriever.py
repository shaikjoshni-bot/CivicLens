import re

from src.rag.document_processor import process_documents


STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "what", "how", "why", "when", "where", "who",
    "does", "do", "did", "can", "could", "would",
    "should", "and", "or", "to", "of", "in", "on",
    "for", "by", "with", "about", "explain", "describe",
    "after", "during", "from", "into", "their", "they",
    "this", "that", "which", "available"
}


def tokenize(text):
    words = re.findall(r"\b[a-zA-Z]{2,}\b", text.lower())
    return set(words) - STOP_WORDS


def retrieve_documents(
    query,
    chunks=None,
    top_k=3,
    min_match_ratio=0.3
):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    if not 0 <= min_match_ratio <= 1:
        raise ValueError("min_match_ratio must be between 0 and 1.")

    if chunks is None:
        chunks = process_documents()

    query_words = tokenize(query)

    if not query_words:
        return []

    results = []

    for chunk in chunks:
        chunk_words = tokenize(chunk["content"])
        matched_words = query_words.intersection(chunk_words)

        score = len(matched_words)
        match_ratio = score / len(query_words)

        if score >= 2 and match_ratio >= min_match_ratio:
            results.append({
                "chunk_id": chunk["chunk_id"],
                "source": chunk["source"],
                "content": chunk["content"],
                "score": score,
                "match_ratio": round(match_ratio, 2)
            })

    results.sort(
        key=lambda item: (item["score"], item["match_ratio"]),
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":
    question = "How can residents report road damage?"
    results = retrieve_documents(question)

    print("\nCIVICLENS RETRIEVAL RESULTS")
    print("=" * 40)

    if not results:
        print("No relevant information found.")
    else:
        for result in results:
            print(
                result["source"],
                "| Score:", result["score"],
                "| Match:", result["match_ratio"]
            )
