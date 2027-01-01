
from src.rag.document_loader import load_documents
from src.rag.text_chunker import chunk_text


def process_documents(chunk_size=500, overlap=100):
    """Load documents and convert them into searchable chunks."""

    documents = load_documents()
    processed_chunks = []

    for document in documents:
        chunks = chunk_text(
            document["content"],
            chunk_size=chunk_size,
            overlap=overlap
        )

        for index, chunk in enumerate(chunks):
            processed_chunks.append({
                "chunk_id": f'{document["source"]}_{index + 1}',
                "source": document["source"],
                "content": chunk
            })

    return processed_chunks


if __name__ == "__main__":
    chunks = process_documents()

    print("\nCIVICLENS DOCUMENT PROCESSOR")
    print("=" * 45)
    print("Total chunks:", len(chunks))

    for chunk in chunks:
        print("\nChunk ID:", chunk["chunk_id"])
        print("Source:", chunk["source"])
        print("Content preview:", chunk["content"][:120])
