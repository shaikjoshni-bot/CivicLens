
from pathlib import Path


KNOWLEDGE_BASE_DIR = Path("knowledge_base")


def load_documents(directory=KNOWLEDGE_BASE_DIR):
    """Load all text documents from the knowledge base."""

    documents = []

    if not directory.exists():
        raise FileNotFoundError(
            f"Knowledge base folder not found: {directory}"
        )

    for file_path in sorted(directory.glob("*.txt")):
        content = file_path.read_text(encoding="utf-8")

        if content.strip():
            documents.append({
                "source": file_path.name,
                "content": content.strip()
            })

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print("CIVICLENS DOCUMENT LOADER")
    print("=" * 40)
    print("Documents loaded:", len(docs))

    for document in docs:
        print("\nSource:", document["source"])
        print("Characters:", len(document["content"]))
